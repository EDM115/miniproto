# geoPointAddress

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/geo-point-address/

## Signature

```tl
geoPointAddress#de4c5d93 flags:# country_iso2:string state:flags.0?string city:flags.1?string street:flags.2?string = GeoPointAddress;
```

## Result type

`GeoPointAddress`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| country_iso2 | string | — | — |  |
| state | flags.0?string | flags.0 | — |  |
| city | flags.1?string | flags.1 | — |  |
| street | flags.2?string | flags.2 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| state | 0 | Controlled by `flags`; present when this bit is set. |
| city | 1 | Controlled by `flags`; present when this bit is set. |
| street | 2 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import GeoPointAddress
```

Public access: `miniproto.raw.types.GeoPointAddress`.

## Result family

[`GeoPointAddress`](https://edm115.github.io/miniproto/reference/telegram/types/results/geo-point-address.md)

## Relationships

- Result family: [`GeoPointAddress`](https://edm115.github.io/miniproto/reference/telegram/types/results/geo-point-address.md)
- Accepted by: [`mediaAreaGeoPoint`](https://edm115.github.io/miniproto/reference/telegram/types/base/media-area-geo-point.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
