# FORM_EXPIRED

Source: https://edm115.github.io/miniproto/reference/telegram/errors/form-expired/

The form was generated more than 10 minutes ago and has expired, please re-generate it using [payments.getPaymentForm](https://core.telegram.org/method/payments.getPaymentForm) and pass the new `form_id`.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`payments.sendStarsForm()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/send-stars-form.md)

## Python error class

```python
from miniproto.errors import FormExpired
```

Public access: `miniproto.errors.FormExpired`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
