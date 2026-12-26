# businessLocation

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/business-location/

## Signature

```tl
businessLocation#ac5c1af7 flags:# geo_point:flags.0?GeoPoint address:string = BusinessLocation;
```

## Result type

`BusinessLocation`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| geo_point | flags.0?GeoPoint | flags.0 | — |  |
| address | string | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| geo_point | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import BusinessLocation
```

Public access: `miniproto.raw.types.BusinessLocation`.

## Result family

[`BusinessLocation`](https://edm115.github.io/miniproto/reference/telegram/types/results/business-location.md)

## Relationships

- Result family: [`BusinessLocation`](https://edm115.github.io/miniproto/reference/telegram/types/results/business-location.md)
- Accepted by: [`userFull`](https://edm115.github.io/miniproto/reference/telegram/types/base/user-full.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
