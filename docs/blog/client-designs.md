---
title: "Does a group rename count as a message?"
description: "Build a three-message preview with miniproto, Telethon and Rust’s grammers, then see why resuming chat history works differently in TDLib."
slug: /blog/client-designs/
generated: false
template: splash
prev: false
next: false
order: 10
date: "2026-12-26"
tags: ["Design", "Ecosystem"]
---

You're adding context above a search result in a Telegram client. Someone in the hiking group wrote “Which car park?” at message 51. You want to show the three messages before it. One is a photo of the trail map, sent without a caption. In the middle of the conversation, someone changed the group name to *Saturday hike (weather permitting)*.  
You'd like to skip the rename and keep the map. Filter out entries with no text and you'll lose the most useful part of the chat.  
The examples use a signed-in user account and a group you've resolved as `peer`. Telegram [reserves `messages.getHistory()` for users](https://core.telegram.org/method/messages.getHistory). A bot token won't do.

## Three messages in miniproto

In miniproto 0.3, you can pass the count straight to [`Client.iter_history()`](../reference/python/miniproto/client/client/iter-history.md).

```python
ids = [message.id async for message in client.iter_history(peer, offset_id=51, limit=3)]
```

Telegram's [pagination rules](https://core.telegram.org/api/offsets) put the first result before the supplied ID when you use `add_offset=0`. That makes 51 the right starting point. Subtract one yourself and you risk skipping the reply at 50.  
In an offline run with five synthetic entries, a fake request handler returned the requested slice each time. The second request found an empty placeholder.

| `offset_id` | Requested limit | Raw entries, newest first         | IDs you get |
| ----------: | --------------: | --------------------------------- | ----------- |
|          51 |               3 | 50 reply, 49 group rename, 48 map | 50, 48      |
|          48 |               1 | 47 empty placeholder              | None        |
|          47 |               1 | 46 reply                          | 46          |

You get `[50, 48, 46]`. The iterator counts ordinary messages toward your limit, including the photo. To choose the next offset, it looks for the lowest positive ID on the raw page. Even a page full of placeholders can move that offset. A page that repeats the same boundary without making progress ends the loop.  
You can see the cost in the middle row. With one message left to find, miniproto requests one entry at a time. Raising `page_size` won't help because the iterator caps each request at the remaining count. In a long run of service messages, you could spend several round trips looking for that last reply.  
For a preview where two replies will do, [`get_history(peer, offset_id=51, limit=3)`](../reference/python/miniproto/client/client/get-history.md) gives you the first page in one history call. For a timeline that needs the group rename, use the [raw API](../concepts/raw-api.md) and keep the `MessageService` entry.

## Counting after the filter in Telethon

In Telethon 1.45, [`iter_messages()`](https://docs.telethon.dev/en/stable/modules/client.html#telethon.client.messages.MessageMethods.iter_messages) also starts before 51 and walks backward by default. With `limit=3` on the same five entries, you get 50, 49 and 48. You can show the rename alongside the conversation or inspect the [message's `action` field](https://docs.telethon.dev/en/stable/modules/custom.html#telethon.tl.custom.message.Message) to leave it out.

```python
ids = []
async for message in client.iter_messages(peer, offset_id=51):
    if message.action is not None:
        continue
    ids.append(message.id)
    if len(ids) == 3:
        break
```

Telethon [skips empty placeholders during history iteration](https://github.com/LonamiWebs/Telethon/blob/v1/telethon/client/messages.py#L173-L191). With the count inside the loop, you get the same three IDs as in miniproto. In the offline run, Telethon asked for up to 100 entries and the fake returned all five in one call. In a busy chat you might fetch a hundred entries to display three.  
There's a catch for a search preview. You might have used `search="car park"` to find message 51. Leave that argument off the second call. Telethon switches to `messages.search()` for a text query, which would give you earlier matches for “car park” and leave out the map.

## Picking a message variant in Rust

In grammers 0.12, you can ask for [history or search results](https://docs.rs/grammers-client/latest/grammers_client/client/struct.Client.html#method.iter_messages) through separate methods. The [history iterator](https://docs.rs/grammers-client/0.12.0/src/grammers_client/client/messages.rs.html#244-248) wraps the raw entries it receives. You can match the [underlying Telegram enum](https://docs.rs/grammers-client/0.12.0/src/grammers_client/message/message.rs.html#35) to pick the ordinary message variant.

```rust
use grammers_client::tl::enums::Message as RawMessage;

let mut history = client.iter_messages(peer).offset_id(51);
let mut ids = Vec::new();
while let Some(message) = history.next().await? {
    if let RawMessage::Message(item) = &message.raw {
        ids.push(item.id);
        if ids.len() == 3 {
            break;
        }
    }
}
```

As in Telethon, applying `.limit(3)` before the filter would spend a slot on the rename. The distinction between an error and a short history is explicit in the Rust signature. [`next()`](https://docs.rs/grammers-client/latest/grammers_client/client/struct.MessageIter.html#method.next) returns a `Result<Option<Message>, InvocationError>`. Inside a function that can return that error, `?` propagates a failed request and `None` ends the loop. If the network drops after the map, your caller can offer a retry. If you've reached the start of the chat, two messages will do.

## Resuming with TDLib

Suppose the reader scrolls up for more. In the three loops above, you can start the next backward scan with the oldest ID you displayed, 46. Keep the ID with its chat.  
In TDLib's C++ [`getChatHistory`](https://core.telegram.org/tdlib/docs/classtd_1_1td__api_1_1get_chat_history.html), `offset = 0` **includes** the starting message. Use the ID from TDLib's own result as `from_message_id`. If you want one older message and set `limit = 1`, you can spend the whole request fetching the one you have.  
Request room for the overlap and discard a row if its ID matches your starting ID. TDLib can return fewer entries than you asked for, so check that you reached an older ID before requesting another page. With `only_local = true`, you can build a preview without network requests. If the local history stops at the rename, you can offer to fetch older messages from Telegram.  
One last test for the preview is to close it after displaying message 50, discard the buffer and open it again. In miniproto, resume before 50. If you saved 48 because you fetched the whole page, you'll skip the map before anyone gets to see it.
