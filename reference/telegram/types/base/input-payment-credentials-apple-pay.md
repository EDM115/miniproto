# inputPaymentCredentialsApplePay

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/input-payment-credentials-apple-pay/

## Signature

```tl
inputPaymentCredentialsApplePay#0aa1c39f payment_data:DataJSON = InputPaymentCredentials;
```

## Result type

`InputPaymentCredentials`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| payment_data | DataJSON | — | — |  |

## Python binding

```python
from miniproto.raw.types import InputPaymentCredentialsApplePay
```

Public access: `miniproto.raw.types.InputPaymentCredentialsApplePay`.

## Result family

[`InputPaymentCredentials`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-payment-credentials.md)

## Relationships

- Result family: [`InputPaymentCredentials`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-payment-credentials.md)
- Related constructors: [`inputPaymentCredentials`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-payment-credentials.md), [`inputPaymentCredentialsGooglePay`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-payment-credentials-google-pay.md), [`inputPaymentCredentialsSaved`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-payment-credentials-saved.md)
- Accepted by: [`payments.sendPaymentForm()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/send-payment-form.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
