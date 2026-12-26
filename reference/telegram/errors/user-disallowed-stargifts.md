# USER_DISALLOWED_STARGIFTS

Source: https://edm115.github.io/miniproto/reference/telegram/errors/user-disallowed-stargifts/

The recipient user has configured restrictions on which categories of star gifts they're willing to accept (unique, limited, or unlimited): the sender attempted to get a payment form for a gift that falls into a category the recipient has blocked.

## Error details

- code: 403
- parameterized: no
- mapped methods: [`payments.getPaymentForm()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/get-payment-form.md)

## Python error class

```python
from miniproto.errors import UserDisallowedStargifts
```

Public access: `miniproto.errors.UserDisallowedStargifts`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
