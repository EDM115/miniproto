---
title: "jsonArray"
description: "Telegram type jsonArray returning JSONValue."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "jsonArray"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0xf7444763"
---

## Signature

```tl
jsonArray#f7444763 value:Vector<JSONValue> = JSONValue;
```

## Result type

`JSONValue`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| value | Vector<JSONValue> | — | — |  |

## Python binding

```python
from miniproto.raw.types import JsonArray
```

Public access: `miniproto.raw.types.JsonArray`.

## Result family

[`JSONValue`](/reference/telegram/types/results/jsonvalue/)

## Relationships

- Result family: [`JSONValue`](/reference/telegram/types/results/jsonvalue/)
- Related constructors: [`jsonBool`](/reference/telegram/types/base/json-bool/), [`jsonNull`](/reference/telegram/types/base/json-null/), [`jsonNumber`](/reference/telegram/types/base/json-number/), [`jsonObject`](/reference/telegram/types/base/json-object/), [`jsonString`](/reference/telegram/types/base/json-string/)
- Accepted by: [`initConnection()`](/reference/telegram/functions/base/init-connection/), [`help.appConfig`](/reference/telegram/types/help/app-config/), [`inputAppEvent`](/reference/telegram/types/base/input-app-event/), [`jsonArray`](/reference/telegram/types/base/json-array/), [`jsonObjectValue`](/reference/telegram/types/base/json-object-value/)

[Schema sources](/reference/telegram/#provenance)
