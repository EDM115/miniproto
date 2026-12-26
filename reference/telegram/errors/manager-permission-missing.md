# MANAGER_PERMISSION_MISSING

Source: https://edm115.github.io/miniproto/reference/telegram/errors/manager-permission-missing/

The specified manager bot does not have the [user](https://core.telegram.org/constructor/user).`bot_can_manage_bots` flag set.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`bots.createBot()`](https://edm115.github.io/miniproto/reference/telegram/functions/bots/create-bot.md)

## Python error class

```python
from miniproto.errors import ManagerPermissionMissing
```

Public access: `miniproto.errors.ManagerPermissionMissing`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
