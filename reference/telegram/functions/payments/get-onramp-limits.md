# payments.getOnrampLimits()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/payments/get-onramp-limits/

## Signature

```tl
payments.getOnrampLimits#80e851fd flags:# provider:string crypto_currency:string base_currency:string payment_method:flags.0?string = OnrampLimits;
```

## Result type

`OnrampLimits`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| provider | string | — | — |  |
| crypto_currency | string | — | — |  |
| base_currency | string | — | — |  |
| payment_method | flags.0?string | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| payment_method | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.functions import PaymentsGetOnrampLimits
```

Public access: `miniproto.raw.functions.PaymentsGetOnrampLimits`.

## Result family

[`OnrampLimits`](https://edm115.github.io/miniproto/reference/telegram/types/results/onramp-limits.md)

## RPC errors

No RPC errors are mapped to this method by the pinned error database.

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`OnrampLimits`](https://edm115.github.io/miniproto/reference/telegram/types/results/onramp-limits.md)
Known selected constructors: [`onrampLimits`](https://edm115.github.io/miniproto/reference/telegram/types/base/onramp-limits.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
