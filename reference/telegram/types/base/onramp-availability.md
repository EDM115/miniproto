# onrampAvailability

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/onramp-availability/

## Signature

```tl
onrampAvailability#f9c84973 flags:# allowed:flags.0?true buy_allowed:flags.1?true country_code:string state:flags.2?string methods:Vector<OnrampMethodAvailability> = OnrampAvailability;
```

## Result type

`OnrampAvailability`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| allowed | flags.0?true | flags.0 | — |  |
| buy_allowed | flags.1?true | flags.1 | — |  |
| country_code | string | — | — |  |
| state | flags.2?string | flags.2 | — |  |
| methods | Vector<OnrampMethodAvailability> | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| allowed | 0 | Controlled by `flags`; present when this bit is set. |
| buy_allowed | 1 | Controlled by `flags`; present when this bit is set. |
| state | 2 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import OnrampAvailability
```

Public access: `miniproto.raw.types.OnrampAvailability`.

## Result family

[`OnrampAvailability`](https://edm115.github.io/miniproto/reference/telegram/types/results/onramp-availability.md)

## Relationships

- Result family: [`OnrampAvailability`](https://edm115.github.io/miniproto/reference/telegram/types/results/onramp-availability.md)
- Returned by: [`payments.getOnrampAvailability()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/get-onramp-availability.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
