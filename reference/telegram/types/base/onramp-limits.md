# onrampLimits

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/onramp-limits/

## Signature

```tl
onrampLimits#7be2677e base_currency:string base_min_amount:string base_max_amount:string crypto_min_amount:string crypto_max_amount:string payment_method:string = OnrampLimits;
```

## Result type

`OnrampLimits`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| base_currency | string | — | — |  |
| base_min_amount | string | — | — |  |
| base_max_amount | string | — | — |  |
| crypto_min_amount | string | — | — |  |
| crypto_max_amount | string | — | — |  |
| payment_method | string | — | — |  |

## Python binding

```python
from miniproto.raw.types import OnrampLimits
```

Public access: `miniproto.raw.types.OnrampLimits`.

## Result family

[`OnrampLimits`](https://edm115.github.io/miniproto/reference/telegram/types/results/onramp-limits.md)

## Relationships

- Result family: [`OnrampLimits`](https://edm115.github.io/miniproto/reference/telegram/types/results/onramp-limits.md)
- Returned by: [`payments.getOnrampLimits()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/get-onramp-limits.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
