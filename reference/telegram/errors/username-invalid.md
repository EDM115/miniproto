# USERNAME_INVALID

Source: https://edm115.github.io/miniproto/reference/telegram/errors/username-invalid/

The provided username is not valid.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`account.checkUsername()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/check-username.md), [`account.toggleUsername()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/toggle-username.md), [`account.updateUsername()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/update-username.md), [`bots.checkUsername()`](https://edm115.github.io/miniproto/reference/telegram/functions/bots/check-username.md), [`bots.createBot()`](https://edm115.github.io/miniproto/reference/telegram/functions/bots/create-bot.md), [`channels.checkUsername()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/check-username.md), [`channels.toggleUsername()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/toggle-username.md), [`channels.updateUsername()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/update-username.md), [`contacts.resolveUsername()`](https://edm115.github.io/miniproto/reference/telegram/functions/contacts/resolve-username.md), [`help.getConfig()`](https://edm115.github.io/miniproto/reference/telegram/functions/help/get-config.md), [`updates.getDifference()`](https://edm115.github.io/miniproto/reference/telegram/functions/updates/get-difference.md)

## Python error class

```python
from miniproto.errors import UsernameInvalid
```

Public access: `miniproto.errors.UsernameInvalid`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
