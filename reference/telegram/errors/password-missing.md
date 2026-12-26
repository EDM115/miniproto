# PASSWORD_MISSING

Source: https://edm115.github.io/miniproto/reference/telegram/errors/password-missing/

You must [enable 2FA](https://core.telegram.org/api/srp) before executing this operation.

## Error details

- code: 400
- parameterized: no
- mapped methods: `channels.editCreator` (unavailable in this API snapshot), [`messages.editChatCreator()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/edit-chat-creator.md), [`messages.getBotCallbackAnswer()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-bot-callback-answer.md), [`payments.getStarsRevenueWithdrawalUrl()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/get-stars-revenue-withdrawal-url.md), `stats.getBroadcastRevenueWithdrawalUrl` (unavailable in this API snapshot)

## Python error class

```python
from miniproto.errors import PasswordMissing
```

Public access: `miniproto.errors.PasswordMissing`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
