# USER_PERMISSION_DENIED

Source: https://edm115.github.io/miniproto/reference/telegram/errors/user-permission-denied/

The user hasn't granted or has revoked the bot's access to change their emoji status using [bots.toggleUserEmojiStatusPermission](https://core.telegram.org/method/bots.toggleUserEmojiStatusPermission).

## Error details

- code: 403
- parameterized: no
- mapped methods: [`bots.updateUserEmojiStatus()`](https://edm115.github.io/miniproto/reference/telegram/functions/bots/update-user-emoji-status.md)

## Python error class

```python
from miniproto.errors import UserPermissionDenied
```

Public access: `miniproto.errors.UserPermissionDenied`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
