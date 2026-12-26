# currencyRate

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/currency-rate/

## Signature

```tl
currencyRate#30d9743c currency:string rate:double = CurrencyRate;
```

## Result type

`CurrencyRate`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| currency | string | — | — |  |
| rate | double | — | — |  |

## Python binding

```python
from miniproto.raw.types import CurrencyRate
```

Public access: `miniproto.raw.types.CurrencyRate`.

## Result family

[`CurrencyRate`](https://edm115.github.io/miniproto/reference/telegram/types/results/currency-rate.md)

## Relationships

- Result family: [`CurrencyRate`](https://edm115.github.io/miniproto/reference/telegram/types/results/currency-rate.md)
- Accepted by: [`payments.currencyRates`](https://edm115.github.io/miniproto/reference/telegram/types/payments/currency-rates.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
