# ENTITY_BOUNDS_INVALID

Source: https://edm115.github.io/miniproto/reference/telegram/errors/entity-bounds-invalid/

A specified [entity offset or length](https://core.telegram.org/api/entities#entity-length) is invalid, see [here &raquo;](https://core.telegram.org/api/entities#entity-length) for info on how to properly compute the entity offset/length.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`help.editUserInfo()`](https://edm115.github.io/miniproto/reference/telegram/functions/help/edit-user-info.md), [`messages.editInlineBotMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/edit-inline-bot-message.md), [`messages.editMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/edit-message.md), [`messages.getWebPagePreview()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-web-page-preview.md), [`messages.saveDraft()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/save-draft.md), [`messages.sendInlineBotResult()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-inline-bot-result.md), [`messages.sendMedia()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-media.md), [`messages.sendMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-message.md), [`messages.sendMultiMedia()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-multi-media.md)

## Python error class

```python
from miniproto.errors import EntityBoundsInvalid
```

Public access: `miniproto.errors.EntityBoundsInvalid`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
