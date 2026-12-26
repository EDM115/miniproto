# SUBSCRIPTION_EXPORT_MISSING

Source: https://edm115.github.io/miniproto/reference/telegram/errors/subscription-export-missing/

You cannot send a [bot subscription invoice](https://core.telegram.org/api/subscriptions#bot-subscriptions) directly, you may only create invoice links using [payments.exportInvoice](https://core.telegram.org/method/payments.exportInvoice).

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.sendMedia()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-media.md)

## Python error class

```python
from miniproto.errors import SubscriptionExportMissing
```

Public access: `miniproto.errors.SubscriptionExportMissing`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
