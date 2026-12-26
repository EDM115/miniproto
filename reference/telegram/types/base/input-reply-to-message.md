# inputReplyToMessage

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/input-reply-to-message/

## Signature

```tl
inputReplyToMessage#75c1ad70 flags:# reply_to_msg_id:int top_msg_id:flags.0?int reply_to_peer_id:flags.1?InputPeer quote_text:flags.2?string quote_entities:flags.3?Vector<MessageEntity> quote_offset:flags.4?int monoforum_peer_id:flags.5?InputPeer todo_item_id:flags.6?int poll_option:flags.7?bytes quote_rich:flags.8?Vector<RichText> = InputReplyTo;
```

## Result type

`InputReplyTo`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| reply_to_msg_id | int | — | — |  |
| top_msg_id | flags.0?int | flags.0 | — |  |
| reply_to_peer_id | flags.1?InputPeer | flags.1 | — |  |
| quote_text | flags.2?string | flags.2 | — |  |
| quote_entities | flags.3?Vector<MessageEntity> | flags.3 | — |  |
| quote_offset | flags.4?int | flags.4 | — |  |
| monoforum_peer_id | flags.5?InputPeer | flags.5 | — |  |
| todo_item_id | flags.6?int | flags.6 | — |  |
| poll_option | flags.7?bytes | flags.7 | — |  |
| quote_rich | flags.8?Vector<RichText> | flags.8 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| top_msg_id | 0 | Controlled by `flags`; present when this bit is set. |
| reply_to_peer_id | 1 | Controlled by `flags`; present when this bit is set. |
| quote_text | 2 | Controlled by `flags`; present when this bit is set. |
| quote_entities | 3 | Controlled by `flags`; present when this bit is set. |
| quote_offset | 4 | Controlled by `flags`; present when this bit is set. |
| monoforum_peer_id | 5 | Controlled by `flags`; present when this bit is set. |
| todo_item_id | 6 | Controlled by `flags`; present when this bit is set. |
| poll_option | 7 | Controlled by `flags`; present when this bit is set. |
| quote_rich | 8 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import InputReplyToMessage
```

Public access: `miniproto.raw.types.InputReplyToMessage`.

## Result family

[`InputReplyTo`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-reply-to.md)

## Relationships

- Result family: [`InputReplyTo`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-reply-to.md)
- Related constructors: [`inputReplyToEphemeralMessage`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-reply-to-ephemeral-message.md), [`inputReplyToMonoForum`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-reply-to-mono-forum.md), [`inputReplyToStory`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-reply-to-story.md)
- Accepted by: [`ephemeral.sendMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/ephemeral/send-message.md), [`messages.forwardMessages()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/forward-messages.md), [`messages.prolongWebView()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/prolong-web-view.md), [`messages.requestWebView()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/request-web-view.md), [`messages.saveDraft()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/save-draft.md), [`messages.sendInlineBotResult()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-inline-bot-result.md), [`messages.sendMedia()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-media.md), [`messages.sendMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-message.md), [`messages.sendMultiMedia()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-multi-media.md), [`messages.sendScreenshotNotification()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-screenshot-notification.md), [`draftMessage`](https://edm115.github.io/miniproto/reference/telegram/types/base/draft-message.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
