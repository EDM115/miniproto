# BUTTON_USER_PRIVACY_RESTRICTED

Source: https://edm115.github.io/miniproto/reference/telegram/errors/button-user-privacy-restricted/

The privacy setting of the user specified in a [inputKeyboardButtonUserProfile](https://core.telegram.org/constructor/inputKeyboardButtonUserProfile) button do not allow creating such a button.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.editMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/edit-message.md), [`messages.sendMedia()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-media.md), [`messages.sendMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-message.md)

## Python error class

```python
from miniproto.errors import ButtonUserPrivacyRestricted
```

Public access: `miniproto.errors.ButtonUserPrivacyRestricted`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
