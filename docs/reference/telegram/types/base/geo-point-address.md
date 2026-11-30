---
title: "geoPointAddress"
description: "Telegram type geoPointAddress returning GeoPointAddress."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "geoPointAddress"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0xde4c5d93"
---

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

[`GeoPointAddress`](/reference/telegram/types/results/geo-point-address/)

## Relationships

- Result family: [`GeoPointAddress`](/reference/telegram/types/results/geo-point-address/)
- Accepted by: [`mediaAreaGeoPoint`](/reference/telegram/types/base/media-area-geo-point/)

[Schema sources](/reference/telegram/#provenance)
