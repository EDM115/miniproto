# inputPaymentCredentialsGooglePay

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/input-payment-credentials-google-pay/

## Signature

```tl
inputPaymentCredentialsGooglePay#8ac32801 payment_token:DataJSON = InputPaymentCredentials;
```

## Result type

`InputPaymentCredentials`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| payment_token | DataJSON | — | — |  |

## Python binding

```python
from miniproto.raw.types import InputPaymentCredentialsGooglePay
```

Public access: `miniproto.raw.types.InputPaymentCredentialsGooglePay`.

## Result family

[`InputPaymentCredentials`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-payment-credentials.md)

## Relationships

- Result family: [`InputPaymentCredentials`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-payment-credentials.md)
- Related constructors: [`inputPaymentCredentials`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-payment-credentials.md), [`inputPaymentCredentialsApplePay`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-payment-credentials-apple-pay.md), [`inputPaymentCredentialsSaved`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-payment-credentials-saved.md)
- Accepted by: [`payments.sendPaymentForm()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/send-payment-form.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
