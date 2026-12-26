# ALLOW_PAYMENT_REQUIRED_%d

Source: https://edm115.github.io/miniproto/reference/telegram/errors/allow-payment-required-403/

This peer charges %d [Telegram Stars](https://core.telegram.org/api/stars) per message, but the `allow_paid_stars` was not set or its value is smaller than %d.

## Error details

- code: 403
- parameterized: yes
- mapped methods: [`messages.forwardMessages()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/forward-messages.md), [`messages.sendInlineBotResult()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-inline-bot-result.md), [`messages.sendMedia()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-media.md), [`messages.sendMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-message.md), [`messages.sendMultiMedia()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-multi-media.md)

## Python error class

```python
from miniproto.errors import AllowPaymentRequiredValue
```

Public access: `miniproto.errors.AllowPaymentRequiredValue`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
