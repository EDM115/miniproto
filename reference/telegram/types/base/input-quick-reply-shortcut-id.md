# inputQuickReplyShortcutId

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/input-quick-reply-shortcut-id/

## Signature

```tl
inputQuickReplyShortcutId#01190cf1 shortcut_id:int = InputQuickReplyShortcut;
```

## Result type

`InputQuickReplyShortcut`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| shortcut_id | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import InputQuickReplyShortcutId
```

Public access: `miniproto.raw.types.InputQuickReplyShortcutId`.

## Result family

[`InputQuickReplyShortcut`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-quick-reply-shortcut.md)

## Relationships

- Result family: [`InputQuickReplyShortcut`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-quick-reply-shortcut.md)
- Related constructors: [`inputQuickReplyShortcut`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-quick-reply-shortcut.md)
- Accepted by: [`messages.forwardMessages()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/forward-messages.md), [`messages.sendInlineBotResult()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-inline-bot-result.md), [`messages.sendMedia()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-media.md), [`messages.sendMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-message.md), [`messages.sendMultiMedia()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-multi-media.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
