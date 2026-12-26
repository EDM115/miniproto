# shippingOption

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/shipping-option/

## Signature

```tl
shippingOption#b6213cdf id:string title:string prices:Vector<LabeledPrice> = ShippingOption;
```

## Result type

`ShippingOption`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| id | string | — | — |  |
| title | string | — | — |  |
| prices | Vector<LabeledPrice> | — | — |  |

## Python binding

```python
from miniproto.raw.types import ShippingOption
```

Public access: `miniproto.raw.types.ShippingOption`.

## Result family

[`ShippingOption`](https://edm115.github.io/miniproto/reference/telegram/types/results/shipping-option.md)

## Relationships

- Result family: [`ShippingOption`](https://edm115.github.io/miniproto/reference/telegram/types/results/shipping-option.md)
- Accepted by: [`messages.setBotShippingResults()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/set-bot-shipping-results.md), [`payments.paymentReceipt`](https://edm115.github.io/miniproto/reference/telegram/types/payments/payment-receipt.md), [`payments.validatedRequestedInfo`](https://edm115.github.io/miniproto/reference/telegram/types/payments/validated-requested-info.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
