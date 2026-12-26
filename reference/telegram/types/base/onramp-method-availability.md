# onrampMethodAvailability

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/onramp-method-availability/

## Signature

```tl
onrampMethodAvailability#9ec8c6a8 flags:# available:flags.0?true payment_method:string = OnrampMethodAvailability;
```

## Result type

`OnrampMethodAvailability`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| available | flags.0?true | flags.0 | — |  |
| payment_method | string | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| available | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import OnrampMethodAvailability
```

Public access: `miniproto.raw.types.OnrampMethodAvailability`.

## Result family

[`OnrampMethodAvailability`](https://edm115.github.io/miniproto/reference/telegram/types/results/onramp-method-availability.md)

## Relationships

- Result family: [`OnrampMethodAvailability`](https://edm115.github.io/miniproto/reference/telegram/types/results/onramp-method-availability.md)
- Accepted by: [`onrampAvailability`](https://edm115.github.io/miniproto/reference/telegram/types/base/onramp-availability.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
