# USERNAME_OCCUPIED

Source: https://edm115.github.io/miniproto/reference/telegram/errors/username-occupied/

The provided username is already occupied.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`account.checkUsername()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/check-username.md), [`account.updateUsername()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/update-username.md), [`bots.checkUsername()`](https://edm115.github.io/miniproto/reference/telegram/functions/bots/check-username.md), [`bots.createBot()`](https://edm115.github.io/miniproto/reference/telegram/functions/bots/create-bot.md), [`channels.checkUsername()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/check-username.md), [`channels.updateUsername()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/update-username.md), [`users.getFullUser()`](https://edm115.github.io/miniproto/reference/telegram/functions/users/get-full-user.md)

## Python error class

```python
from miniproto.errors import UsernameOccupied
```

Public access: `miniproto.errors.UsernameOccupied`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
