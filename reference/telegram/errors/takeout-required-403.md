# TAKEOUT_REQUIRED

Source: https://edm115.github.io/miniproto/reference/telegram/errors/takeout-required-403/

A [takeout](https://core.telegram.org/api/takeout) session needs to be initialized first, [see here &raquo; for more info](https://core.telegram.org/api/takeout).

## Error details

- code: 403
- parameterized: no
- mapped methods: [`account.finishTakeoutSession()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/finish-takeout-session.md), [`channels.getLeftChannels()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/get-left-channels.md), [`contacts.getSaved()`](https://edm115.github.io/miniproto/reference/telegram/functions/contacts/get-saved.md)

## Python error class

```python
from miniproto.errors import TakeoutRequired403
```

Public access: `miniproto.errors.TakeoutRequired403`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
