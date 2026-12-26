---
title: "jsonNull"
description: "Telegram type jsonNull returning JSONValue."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "jsonNull"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x3f6d7b68"
---

## Signature

```tl
jsonNull#3f6d7b68 = JSONValue;
```

## Result type

`JSONValue`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| — | — | — | — | This declaration has no parameters. |

## Python binding

```python
from miniproto.raw.types import JsonNull
```

Public access: `miniproto.raw.types.JsonNull`.

## Result family

[`JSONValue`](/reference/telegram/types/results/jsonvalue/)

## Relationships

- Result family: [`JSONValue`](/reference/telegram/types/results/jsonvalue/)
- Related constructors: [`jsonArray`](/reference/telegram/types/base/json-array/), [`jsonBool`](/reference/telegram/types/base/json-bool/), [`jsonNumber`](/reference/telegram/types/base/json-number/), [`jsonObject`](/reference/telegram/types/base/json-object/), [`jsonString`](/reference/telegram/types/base/json-string/)
- Accepted by: [`initConnection()`](/reference/telegram/functions/base/init-connection/), [`help.appConfig`](/reference/telegram/types/help/app-config/), [`inputAppEvent`](/reference/telegram/types/base/input-app-event/), [`jsonArray`](/reference/telegram/types/base/json-array/), [`jsonObjectValue`](/reference/telegram/types/base/json-object-value/)

[Schema sources](/reference/telegram/#provenance)
