# ALLOW_PAYMENT_REQUIRED

Source: https://edm115.github.io/miniproto/reference/telegram/errors/allow-payment-required/

This peer only accepts [paid messages &raquo;](https://core.telegram.org/api/paid-messages): this error is only emitted for older layers without paid messages support, so the client must be updated in order to use paid messages.  .

## Error details

- code: 406
- parameterized: no
- mapped methods: [`messages.forwardMessages()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/forward-messages.md), [`messages.sendMedia()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-media.md), [`messages.sendMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-message.md)

## Python error class

```python
from miniproto.errors import AllowPaymentRequired
```

Public access: `miniproto.errors.AllowPaymentRequired`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
