# STARS_FORM_AMOUNT_MISMATCH

Source: https://edm115.github.io/miniproto/reference/telegram/errors/stars-form-amount-mismatch/

The form amount has changed, please fetch the new form using [payments.getPaymentForm](https://core.telegram.org/method/payments.getPaymentForm) and restart the process.

## Error details

- code: 406
- parameterized: no
- mapped methods: [`payments.getPaymentForm()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/get-payment-form.md), [`payments.sendStarsForm()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/send-stars-form.md)

## Python error class

```python
from miniproto.errors import StarsFormAmountMismatch
```

Public access: `miniproto.errors.StarsFormAmountMismatch`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
