---
title: "miniproto vs Telethon for a busy inbox"
description: "A short command and a long-running inbox point to different choices. We timed both, from the first import to the last callback in a burst."
slug: "/blog/miniproto-vs-telethon/"
generated: false
template: "splash"
prev: false
next: false
order: 2
date: "2026-12-26"
tags: ["Comparisons", "Python"]
---

Imagine two programs that read the same Telegram account. One runs when you type a command, prints a few messages and exits. The other sits in a service for weeks, copying incoming messages to a queue. Which one would you optimize for?  
We build miniproto. For the second program, I’d start with Telethon. Our measurements explain why.

## Where the time goes

A fresh Python process imported each library and serialized `help.getConfig()`. We stopped before connecting to Telegram. On CPython 3.14.8 the median over eleven processes was **3.22 ms** for miniproto 0.3.0 and **55.22 ms** for Telethon 1.46.0. Peak resident memory was about 27 and 66 MiB respectively, including Python.  
If your command also needs to create a transport key, a network round trip can dwarf that saving. Our [live sample](../benchmarks.md#live) took over a second to get from a fresh session to a checked configuration. Reusing the session is worth trying before rewriting the command.

## What changes when the client stays open

We gave each client 10,000 saved peers and a warm encrypted connection to a local server. During two minutes, it delivered 89,000 messages in order and answered 480 history requests. Ten bursts sent 2,000 messages at once. Each callback checked the ID, sender and text.

| In the fast-handler run                     | miniproto | Telethon |
| ------------------------------------------- | --------: | -------: |
| Median time to the last callback in a burst |    282 ms |    51 ms |
| Mean CPU at 2,000 messages a second         |     39.4% |    10.2% |
| Peak resident memory                        |  80.4 MiB | 88.3 MiB |

Telethon finished the typical burst much sooner. Its [sequential update mode](https://docs.telethon.dev/en/stable/modules/client.html#telethon.client.telegramclient.TelegramClient) kept the callbacks in order. With concurrent dispatch, measuring the start of the last callback would tell us very little about when the other callbacks finished.  
Now take the network sender, session updates and event dispatch out of the picture. In the [raw replay](../benchmarks.md#traffic) the medians were 12.6 ms for miniproto and 15.8 ms for Telethon. The order flipped. Choosing a client from a serializer benchmark alone would have given our inbox a rough Monday.

## Filter before doing expensive work

Telethon’s [NewMessage event builder](https://docs.telethon.dev/en/stable/modules/events.html#telethon.events.newmessage.NewMessage) can select a chat and a pattern before your handler runs. The following example accepts one command in a known chat. Supply a connected client and the numeric ID of a private chat.

```python
from telethon import events, types


def watch(client, chat_id, queue):
    @client.on(events.NewMessage(chats=types.PeerUser(chat_id), pattern=r"^/index\Z"))
    async def index(event):
        await queue.put((event.chat_id, event.id))
```

With miniproto the condition lives in the handler. For this private chat, the peer ID is the user’s positive numeric ID.

```python
from miniproto import NewMessage


def watch(client, chat_id, queue):
    @client.on(NewMessage)
    async def index(event):
        msg = event.message
        if msg is not None and msg.peer.kind == "user" and msg.peer.id == chat_id and msg.text == "/index":
            await queue.put((msg.peer.id, msg.id))
```

A group and a user can have the same numeric ID. The miniproto handler checks the peer kind as well. Telethon 1.46.0 accepts a positive integer in `chats` as a match for any peer kind carrying that ID. Passing `PeerUser(chat_id)` keeps the filter on the private chat.  
Both examples wait when a bounded queue fills. The benchmark never inserted into that queue. A real indexer also has to decide whether to block, spill work to disk or reject new jobs. Read [what happens when an update queue fills](./update-gaps.md) before choosing.

## Which would I keep?

For a service that already uses Telethon’s event filters and conversations, I’d keep them. The burst result is another reason to stay. For a small raw API tool, or a program that needs miniproto’s [shared transfer budget](../guides/media.md), I’d try miniproto first. Measure your own handler with both libraries before migrating a running inbox.
