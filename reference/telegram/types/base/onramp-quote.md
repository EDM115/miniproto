# onrampQuote

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/onramp-quote/

## Signature

```tl
onrampQuote#7a8011e9 base_currency:string base_amount:string crypto_currency:string crypto_amount:string crypto_price:string fee_amount:string extra_fee_amount:string network_fee_amount:string total_amount:string payment_method:string expires_date:int = OnrampQuote;
```

## Result type

`OnrampQuote`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| base_currency | string | — | — |  |
| base_amount | string | — | — |  |
| crypto_currency | string | — | — |  |
| crypto_amount | string | — | — |  |
| crypto_price | string | — | — |  |
| fee_amount | string | — | — |  |
| extra_fee_amount | string | — | — |  |
| network_fee_amount | string | — | — |  |
| total_amount | string | — | — |  |
| payment_method | string | — | — |  |
| expires_date | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import OnrampQuote
```

Public access: `miniproto.raw.types.OnrampQuote`.

## Result family

[`OnrampQuote`](https://edm115.github.io/miniproto/reference/telegram/types/results/onramp-quote.md)

## Relationships

- Result family: [`OnrampQuote`](https://edm115.github.io/miniproto/reference/telegram/types/results/onramp-quote.md)
- Returned by: [`payments.getOnrampQuote()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/get-onramp-quote.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
