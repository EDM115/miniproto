# BUSINESS_RECIPIENTS_EMPTY

Source: https://edm115.github.io/miniproto/reference/telegram/errors/business-recipients-empty/

You didn't set any flag in inputBusinessBotRecipients, thus the bot cannot work with *any* peer.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`account.updateConnectedBot()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/update-connected-bot.md)

## Python error class

```python
from miniproto.errors import BusinessRecipientsEmpty
```

Public access: `miniproto.errors.BusinessRecipientsEmpty`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
