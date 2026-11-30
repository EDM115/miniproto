---
title: "timezone"
description: "Telegram type timezone returning Timezone."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "timezone"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0xff9289f5"
---

## Signature

```tl
timezone#ff9289f5 id:string name:string utc_offset:int = Timezone;
```

## Result type

`Timezone`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| id | string | — | — |  |
| name | string | — | — |  |
| utc_offset | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import Timezone
```

Public access: `miniproto.raw.types.Timezone`.

## Result family

[`Timezone`](/reference/telegram/types/results/timezone/)

## Relationships

- Result family: [`Timezone`](/reference/telegram/types/results/timezone/)
- Accepted by: [`help.timezonesList`](/reference/telegram/types/help/timezones-list/)

[Schema sources](/reference/telegram/#provenance)
