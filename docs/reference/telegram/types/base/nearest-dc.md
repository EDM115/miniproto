---
title: "nearestDc"
description: "Telegram type nearestDc returning NearestDc."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "nearestDc"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x8e1a1775"
---

## Signature

```tl
nearestDc#8e1a1775 country:string this_dc:int nearest_dc:int = NearestDc;
```

## Result type

`NearestDc`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| country | string | — | — |  |
| this_dc | int | — | — |  |
| nearest_dc | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import NearestDc
```

Public access: `miniproto.raw.types.NearestDc`.

## Result family

[`NearestDc`](/reference/telegram/types/results/nearest-dc/)

## Relationships

- Result family: [`NearestDc`](/reference/telegram/types/results/nearest-dc/)
- Returned by: [`help.getNearestDc()`](/reference/telegram/functions/help/get-nearest-dc/)

[Schema sources](/reference/telegram/#provenance)
