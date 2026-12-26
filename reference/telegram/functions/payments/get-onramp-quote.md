# payments.getOnrampQuote()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/payments/get-onramp-quote/

## Signature

```tl
payments.getOnrampQuote#e06645fa flags:# provider:string crypto_currency:string base_currency:string base_amount:flags.0?string crypto_amount:flags.1?string payment_method:flags.2?string = OnrampQuote;
```

## Result type

`OnrampQuote`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| provider | string | — | — |  |
| crypto_currency | string | — | — |  |
| base_currency | string | — | — |  |
| base_amount | flags.0?string | flags.0 | — |  |
| crypto_amount | flags.1?string | flags.1 | — |  |
| payment_method | flags.2?string | flags.2 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| base_amount | 0 | Controlled by `flags`; present when this bit is set. |
| crypto_amount | 1 | Controlled by `flags`; present when this bit is set. |
| payment_method | 2 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.functions import PaymentsGetOnrampQuote
```

Public access: `miniproto.raw.functions.PaymentsGetOnrampQuote`.

## Result family

[`OnrampQuote`](https://edm115.github.io/miniproto/reference/telegram/types/results/onramp-quote.md)

## RPC errors

No RPC errors are mapped to this method by the pinned error database.

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`OnrampQuote`](https://edm115.github.io/miniproto/reference/telegram/types/results/onramp-quote.md)
Known selected constructors: [`onrampQuote`](https://edm115.github.io/miniproto/reference/telegram/types/base/onramp-quote.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
