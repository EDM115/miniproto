# ADMIN_RIGHTS_EMPTY

Source: https://edm115.github.io/miniproto/reference/telegram/errors/admin-rights-empty/

The chatAdminRights constructor passed in keyboardButtonRequestPeer.peer_type.user_admin_rights has no rights set (i.e. flags is 0).

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.sendMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-message.md)

## Python error class

```python
from miniproto.errors import AdminRightsEmpty
```

Public access: `miniproto.errors.AdminRightsEmpty`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
