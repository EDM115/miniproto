# inputReplyToStory

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/input-reply-to-story/

## Signature

```tl
inputReplyToStory#5881323a peer:InputPeer story_id:int = InputReplyTo;
```

## Result type

`InputReplyTo`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| peer | InputPeer | — | — |  |
| story_id | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import InputReplyToStory
```

Public access: `miniproto.raw.types.InputReplyToStory`.

## Result family

[`InputReplyTo`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-reply-to.md)

## Relationships

- Result family: [`InputReplyTo`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-reply-to.md)
- Related constructors: [`inputReplyToEphemeralMessage`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-reply-to-ephemeral-message.md), [`inputReplyToMessage`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-reply-to-message.md), [`inputReplyToMonoForum`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-reply-to-mono-forum.md)
- Accepted by: [`ephemeral.sendMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/ephemeral/send-message.md), [`messages.forwardMessages()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/forward-messages.md), [`messages.prolongWebView()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/prolong-web-view.md), [`messages.requestWebView()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/request-web-view.md), [`messages.saveDraft()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/save-draft.md), [`messages.sendInlineBotResult()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-inline-bot-result.md), [`messages.sendMedia()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-media.md), [`messages.sendMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-message.md), [`messages.sendMultiMedia()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-multi-media.md), [`messages.sendScreenshotNotification()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-screenshot-notification.md), [`draftMessage`](https://edm115.github.io/miniproto/reference/telegram/types/base/draft-message.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
