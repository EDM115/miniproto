# inputReplyToMonoForum

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/input-reply-to-mono-forum/

## Signature

```tl
inputReplyToMonoForum#69d66c45 monoforum_peer_id:InputPeer = InputReplyTo;
```

## Result type

`InputReplyTo`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| monoforum_peer_id | InputPeer | — | — |  |

## Python binding

```python
from miniproto.raw.types import InputReplyToMonoForum
```

Public access: `miniproto.raw.types.InputReplyToMonoForum`.

## Result family

[`InputReplyTo`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-reply-to.md)

## Relationships

- Result family: [`InputReplyTo`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-reply-to.md)
- Related constructors: [`inputReplyToEphemeralMessage`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-reply-to-ephemeral-message.md), [`inputReplyToMessage`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-reply-to-message.md), [`inputReplyToStory`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-reply-to-story.md)
- Accepted by: [`ephemeral.sendMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/ephemeral/send-message.md), [`messages.forwardMessages()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/forward-messages.md), [`messages.prolongWebView()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/prolong-web-view.md), [`messages.requestWebView()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/request-web-view.md), [`messages.saveDraft()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/save-draft.md), [`messages.sendInlineBotResult()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-inline-bot-result.md), [`messages.sendMedia()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-media.md), [`messages.sendMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-message.md), [`messages.sendMultiMedia()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-multi-media.md), [`messages.sendScreenshotNotification()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-screenshot-notification.md), [`draftMessage`](https://edm115.github.io/miniproto/reference/telegram/types/base/draft-message.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
