---
title: "jsonObject"
description: "Telegram type jsonObject returning JSONValue."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "jsonObject"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x99c1d49d"
---

## Signature

```tl
jsonObject#99c1d49d value:Vector<JSONObjectValue> = JSONValue;
```

## Result type

`JSONValue`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| value | Vector<JSONObjectValue> | — | — |  |

## Python binding

```python
from miniproto.raw.types import JsonObject
```

Public access: `miniproto.raw.types.JsonObject`.

## Result family

[`JSONValue`](/reference/telegram/types/results/jsonvalue/)

## Relationships

- Result family: [`JSONValue`](/reference/telegram/types/results/jsonvalue/)
- Related constructors: [`jsonArray`](/reference/telegram/types/base/json-array/), [`jsonBool`](/reference/telegram/types/base/json-bool/), [`jsonNull`](/reference/telegram/types/base/json-null/), [`jsonNumber`](/reference/telegram/types/base/json-number/), [`jsonString`](/reference/telegram/types/base/json-string/)
- Accepted by: [`initConnection()`](/reference/telegram/functions/base/init-connection/), [`help.appConfig`](/reference/telegram/types/help/app-config/), [`inputAppEvent`](/reference/telegram/types/base/input-app-event/), [`jsonArray`](/reference/telegram/types/base/json-array/), [`jsonObjectValue`](/reference/telegram/types/base/json-object-value/)

[Schema sources](/reference/telegram/#provenance)
