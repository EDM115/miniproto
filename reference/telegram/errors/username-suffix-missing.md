# USERNAME_SUFFIX_MISSING

Source: https://edm115.github.io/miniproto/reference/telegram/errors/username-suffix-missing/

The required `bot` suffix is missing from the passed username.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`bots.checkUsername()`](https://edm115.github.io/miniproto/reference/telegram/functions/bots/check-username.md), [`bots.createBot()`](https://edm115.github.io/miniproto/reference/telegram/functions/bots/create-bot.md)

## Python error class

```python
from miniproto.errors import UsernameSuffixMissing
```

Public access: `miniproto.errors.UsernameSuffixMissing`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
