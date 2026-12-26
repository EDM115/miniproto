---
title: "langPackStringDeleted"
description: "Telegram type langPackStringDeleted returning LangPackString."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "langPackStringDeleted"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x2979eeb2"
---

## Signature

```tl
langPackStringDeleted#2979eeb2 key:string = LangPackString;
```

## Result type

`LangPackString`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| key | string | — | — |  |

## Python binding

```python
from miniproto.raw.types import LangPackStringDeleted
```

Public access: `miniproto.raw.types.LangPackStringDeleted`.

## Result family

[`LangPackString`](/reference/telegram/types/results/lang-pack-string/)

## Relationships

- Result family: [`LangPackString`](/reference/telegram/types/results/lang-pack-string/)
- Related constructors: [`langPackString`](/reference/telegram/types/base/lang-pack-string/), [`langPackStringPluralized`](/reference/telegram/types/base/lang-pack-string-pluralized/)
- Accepted by: [`langPackDifference`](/reference/telegram/types/base/lang-pack-difference/)
- Returned by: [`langpack.getStrings()`](/reference/telegram/functions/langpack/get-strings/)

[Schema sources](/reference/telegram/#provenance)
