---
title: "messages.getQuickReplyMessages"
description: "Telegram function messages.getQuickReplyMessages() returning messages.Messages."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "messages.getQuickReplyMessages"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0x94a495c3"
---

## Signature

```tl
messages.getQuickReplyMessages#94a495c3 flags:# shortcut_id:int id:flags.0?Vector<int> hash:long = messages.Messages;
```

## Result type

`messages.Messages`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| shortcut_id | int | — | — |  |
| id | flags.0?Vector<int> | flags.0 | — |  |
| hash | long | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| id | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.functions import MessagesGetQuickReplyMessages
```

Public access: `miniproto.raw.functions.MessagesGetQuickReplyMessages`.

## Result family

[`messages.Messages`](/reference/telegram/types/results/messages-messages/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`SHORTCUT_INVALID`](/reference/telegram/errors/shortcut-invalid/) | The specified shortcut is invalid. |
| 401 | [`AUTH_KEY_UNREGISTERED`](/reference/telegram/errors/auth-key-unregistered/) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`messages.Messages`](/reference/telegram/types/results/messages-messages/)
Known selected constructors: [`messages.channelMessages`](/reference/telegram/types/messages/channel-messages/), [`messages.messages`](/reference/telegram/types/messages/messages/), [`messages.messagesNotModified`](/reference/telegram/types/messages/messages-not-modified/), [`messages.messagesSlice`](/reference/telegram/types/messages/messages-slice/)

## Related methods

[`channels.getMessages()`](/reference/telegram/functions/channels/get-messages/), [`channels.searchPosts()`](/reference/telegram/functions/channels/search-posts/), [`messages.getHistory()`](/reference/telegram/functions/messages/get-history/), [`messages.getMessages()`](/reference/telegram/functions/messages/get-messages/), [`messages.getPersonalChannelHistory()`](/reference/telegram/functions/messages/get-personal-channel-history/), [`messages.getRecentLocations()`](/reference/telegram/functions/messages/get-recent-locations/), [`messages.getReplies()`](/reference/telegram/functions/messages/get-replies/), [`messages.getRichMessage()`](/reference/telegram/functions/messages/get-rich-message/), [`messages.getSavedHistory()`](/reference/telegram/functions/messages/get-saved-history/), [`messages.getScheduledHistory()`](/reference/telegram/functions/messages/get-scheduled-history/), [`messages.getScheduledMessages()`](/reference/telegram/functions/messages/get-scheduled-messages/), [`messages.getUnreadMentions()`](/reference/telegram/functions/messages/get-unread-mentions/), [`messages.getUnreadPollVotes()`](/reference/telegram/functions/messages/get-unread-poll-votes/), [`messages.getUnreadReactions()`](/reference/telegram/functions/messages/get-unread-reactions/), [`messages.search()`](/reference/telegram/functions/messages/search/), [`messages.searchGlobal()`](/reference/telegram/functions/messages/search-global/), [`messages.searchSentMedia()`](/reference/telegram/functions/messages/search-sent-media/)

## Availability evidence

- user only

[Schema sources](/reference/telegram/#provenance)
