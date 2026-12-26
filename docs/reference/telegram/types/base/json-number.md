---
title: "jsonNumber"
description: "Telegram type jsonNumber returning JSONValue."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "jsonNumber"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x2be0dfa4"
---

## Signature

```tl
jsonNumber#2be0dfa4 value:double = JSONValue;
```

## Result type

`JSONValue`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| value | double | — | — |  |

## Python binding

```python
from miniproto.raw.types import JsonNumber
```

Public access: `miniproto.raw.types.JsonNumber`.

## Result family

[`JSONValue`](/reference/telegram/types/results/jsonvalue/)

## Relationships

- Result family: [`JSONValue`](/reference/telegram/types/results/jsonvalue/)
- Related constructors: [`jsonArray`](/reference/telegram/types/base/json-array/), [`jsonBool`](/reference/telegram/types/base/json-bool/), [`jsonNull`](/reference/telegram/types/base/json-null/), [`jsonObject`](/reference/telegram/types/base/json-object/), [`jsonString`](/reference/telegram/types/base/json-string/)
- Accepted by: [`initConnection()`](/reference/telegram/functions/base/init-connection/), [`help.appConfig`](/reference/telegram/types/help/app-config/), [`inputAppEvent`](/reference/telegram/types/base/input-app-event/), [`jsonArray`](/reference/telegram/types/base/json-array/), [`jsonObjectValue`](/reference/telegram/types/base/json-object-value/)

[Schema sources](/reference/telegram/#provenance)
