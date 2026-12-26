# inputPaymentCredentialsSaved

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/input-payment-credentials-saved/

## Signature

```tl
inputPaymentCredentialsSaved#c10eb2cf id:string tmp_password:bytes = InputPaymentCredentials;
```

## Result type

`InputPaymentCredentials`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| id | string | — | — |  |
| tmp_password | bytes | — | — |  |

## Python binding

```python
from miniproto.raw.types import InputPaymentCredentialsSaved
```

Public access: `miniproto.raw.types.InputPaymentCredentialsSaved`.

## Result family

[`InputPaymentCredentials`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-payment-credentials.md)

## Relationships

- Result family: [`InputPaymentCredentials`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-payment-credentials.md)
- Related constructors: [`inputPaymentCredentials`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-payment-credentials.md), [`inputPaymentCredentialsApplePay`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-payment-credentials-apple-pay.md), [`inputPaymentCredentialsGooglePay`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-payment-credentials-google-pay.md)
- Accepted by: [`payments.sendPaymentForm()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/send-payment-form.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
