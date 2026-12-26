# USER_DELETED

Source: https://edm115.github.io/miniproto/reference/telegram/errors/user-deleted/

You can't send this secret message because the other participant deleted their account.

## Error details

- code: 403
- parameterized: no
- mapped methods: [`messages.sendEncryptedService()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-encrypted-service.md)

## Python error class

```python
from miniproto.errors import UserDeleted
```

Public access: `miniproto.errors.UserDeleted`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
