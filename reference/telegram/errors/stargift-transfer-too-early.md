# STARGIFT_TRANSFER_TOO_EARLY_%d

Source: https://edm115.github.io/miniproto/reference/telegram/errors/stargift-transfer-too-early/

You cannot transfer this gift yet, wait %d seconds.

## Error details

- code: 400
- parameterized: yes
- mapped methods: [`payments.getPaymentForm()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/get-payment-form.md), [`payments.transferStarGift()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/transfer-star-gift.md)

## Python error class

```python
from miniproto.errors import StargiftTransferTooEarly
```

Public access: `miniproto.errors.StargiftTransferTooEarly`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
