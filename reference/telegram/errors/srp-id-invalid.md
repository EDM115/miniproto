# SRP_ID_INVALID

Source: https://edm115.github.io/miniproto/reference/telegram/errors/srp-id-invalid/

Invalid SRP ID provided.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`account.updatePasswordSettings()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/update-password-settings.md), [`auth.checkPassword()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/check-password.md), `channels.editCreator` (unavailable in this API snapshot), [`messages.editChatCreator()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/edit-chat-creator.md)

## Python error class

```python
from miniproto.errors import SrpIdInvalid
```

Public access: `miniproto.errors.SrpIdInvalid`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
