# payments.currencyRates

Source: https://edm115.github.io/miniproto/reference/telegram/types/payments/currency-rates/

## Signature

```tl
payments.currencyRates#bbcce4c2 rates:Vector<CurrencyRate> = payments.CurrencyRates;
```

## Result type

`payments.CurrencyRates`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| rates | Vector<CurrencyRate> | — | — |  |

## Python binding

```python
from miniproto.raw.types import PaymentsCurrencyRates
```

Public access: `miniproto.raw.types.PaymentsCurrencyRates`.

## Result family

[`payments.CurrencyRates`](https://edm115.github.io/miniproto/reference/telegram/types/results/payments-currency-rates.md)

## Relationships

- Result family: [`payments.CurrencyRates`](https://edm115.github.io/miniproto/reference/telegram/types/results/payments-currency-rates.md)
- Returned by: [`payments.getCurrencyRates()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/get-currency-rates.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
