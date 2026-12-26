# messages.getMessages()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-messages/

## Signature

```tl
messages.getMessages#63c66506 id:Vector<InputMessage> = messages.Messages;
```

## Result type

`messages.Messages`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| id | Vector<InputMessage> | — | — |  |

## Python binding

```python
from miniproto.raw.functions import MessagesGetMessages
```

Public access: `miniproto.raw.functions.MessagesGetMessages`.

## Result family

[`messages.Messages`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-messages.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`MESSAGE_ID_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/message-id-invalid.md) | The provided message id is invalid. |
| 400 | [`MSG_ID_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/msg-id-invalid.md) | Invalid message ID provided. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

[`InputMessage`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-message.md)
Known selected constructors: [`inputMessageCallbackQuery`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-message-callback-query.md), [`inputMessageID`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-message-id.md), [`inputMessagePinned`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-message-pinned.md), [`inputMessageReplyTo`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-message-reply-to.md)

## Returned types

[`messages.Messages`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-messages.md)
Known selected constructors: [`messages.channelMessages`](https://edm115.github.io/miniproto/reference/telegram/types/messages/channel-messages.md), [`messages.messages`](https://edm115.github.io/miniproto/reference/telegram/types/messages/messages.md), [`messages.messagesNotModified`](https://edm115.github.io/miniproto/reference/telegram/types/messages/messages-not-modified.md), [`messages.messagesSlice`](https://edm115.github.io/miniproto/reference/telegram/types/messages/messages-slice.md)

## Related methods

[`channels.getMessages()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/get-messages.md), [`channels.searchPosts()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/search-posts.md), [`messages.getHistory()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-history.md), [`messages.getPersonalChannelHistory()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-personal-channel-history.md), [`messages.getQuickReplyMessages()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-quick-reply-messages.md), [`messages.getRecentLocations()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-recent-locations.md), [`messages.getReplies()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-replies.md), [`messages.getRichMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-rich-message.md), [`messages.getSavedHistory()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-saved-history.md), [`messages.getScheduledHistory()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-scheduled-history.md), [`messages.getScheduledMessages()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-scheduled-messages.md), [`messages.getUnreadMentions()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-unread-mentions.md), [`messages.getUnreadPollVotes()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-unread-poll-votes.md), [`messages.getUnreadReactions()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-unread-reactions.md), [`messages.search()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/search.md), [`messages.searchGlobal()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/search-global.md), [`messages.searchSentMedia()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/search-sent-media.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
