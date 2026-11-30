---
title: "businessLocation"
description: "Telegram type businessLocation returning BusinessLocation."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "businessLocation"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0xac5c1af7"
---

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

[`BusinessLocation`](/reference/telegram/types/results/business-location/)

## Relationships

- Result family: [`BusinessLocation`](/reference/telegram/types/results/business-location/)
- Accepted by: [`userFull`](/reference/telegram/types/base/user-full/)

[Schema sources](/reference/telegram/#provenance)
