---
title: "jsonObjectValue"
description: "Telegram type jsonObjectValue returning JSONObjectValue."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "jsonObjectValue"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0xc0de1bd9"
---

## Signature

```tl
jsonObjectValue#c0de1bd9 key:string value:JSONValue = JSONObjectValue;
```

## Result type

`JSONObjectValue`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| key | string | — | — |  |
| value | JSONValue | — | — |  |

## Python binding

```python
from miniproto.raw.types import JsonObjectValue
```

Public access: `miniproto.raw.types.JsonObjectValue`.

## Result family

[`JSONObjectValue`](/reference/telegram/types/results/jsonobject-value/)

## Relationships

- Result family: [`JSONObjectValue`](/reference/telegram/types/results/jsonobject-value/)
- Accepted by: [`jsonObject`](/reference/telegram/types/base/json-object/)

[Schema sources](/reference/telegram/#provenance)
