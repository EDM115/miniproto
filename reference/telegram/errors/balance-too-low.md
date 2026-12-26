# BALANCE_TOO_LOW

Source: https://edm115.github.io/miniproto/reference/telegram/errors/balance-too-low/

The transaction cannot be completed because the current [Telegram Stars balance](https://core.telegram.org/api/stars) is too low.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.sendMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-message.md), [`messages.sendPaidReaction()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-paid-reaction.md), [`payments.sendStarsForm()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/send-stars-form.md)

## Python error class

```python
from miniproto.errors import BalanceTooLow
```

Public access: `miniproto.errors.BalanceTooLow`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
