# payments.getOnrampAvailability()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/payments/get-onramp-availability/

## Signature

```tl
payments.getOnrampAvailability#2ec29951 flags:# provider:string crypto_currency:string base_currency:flags.0?string = OnrampAvailability;
```

## Result type

`OnrampAvailability`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| provider | string | — | — |  |
| crypto_currency | string | — | — |  |
| base_currency | flags.0?string | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| base_currency | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.functions import PaymentsGetOnrampAvailability
```

Public access: `miniproto.raw.functions.PaymentsGetOnrampAvailability`.

## Result family

[`OnrampAvailability`](https://edm115.github.io/miniproto/reference/telegram/types/results/onramp-availability.md)

## RPC errors

No RPC errors are mapped to this method by the pinned error database.

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`OnrampAvailability`](https://edm115.github.io/miniproto/reference/telegram/types/results/onramp-availability.md)
Known selected constructors: [`onrampAvailability`](https://edm115.github.io/miniproto/reference/telegram/types/base/onramp-availability.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
