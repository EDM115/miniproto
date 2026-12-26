# inputPaymentCredentials

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/input-payment-credentials/

## Signature

```tl
inputPaymentCredentials#3417d728 flags:# save:flags.0?true data:DataJSON = InputPaymentCredentials;
```

## Result type

`InputPaymentCredentials`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| save | flags.0?true | flags.0 | — |  |
| data | DataJSON | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| save | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import InputPaymentCredentials
```

Public access: `miniproto.raw.types.InputPaymentCredentials`.

## Result family

[`InputPaymentCredentials`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-payment-credentials.md)

## Relationships

- Result family: [`InputPaymentCredentials`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-payment-credentials.md)
- Related constructors: [`inputPaymentCredentialsApplePay`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-payment-credentials-apple-pay.md), [`inputPaymentCredentialsGooglePay`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-payment-credentials-google-pay.md), [`inputPaymentCredentialsSaved`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-payment-credentials-saved.md)
- Accepted by: [`payments.sendPaymentForm()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/send-payment-form.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
