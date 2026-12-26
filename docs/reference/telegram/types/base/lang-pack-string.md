---
title: "langPackString"
description: "Telegram type langPackString returning LangPackString."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "langPackString"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0xcad181f6"
---

## Signature

```tl
langPackString#cad181f6 key:string value:string = LangPackString;
```

## Result type

`LangPackString`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| key | string | — | — |  |
| value | string | — | — |  |

## Python binding

```python
from miniproto.raw.types import LangPackString
```

Public access: `miniproto.raw.types.LangPackString`.

## Result family

[`LangPackString`](/reference/telegram/types/results/lang-pack-string/)

## Relationships

- Result family: [`LangPackString`](/reference/telegram/types/results/lang-pack-string/)
- Related constructors: [`langPackStringDeleted`](/reference/telegram/types/base/lang-pack-string-deleted/), [`langPackStringPluralized`](/reference/telegram/types/base/lang-pack-string-pluralized/)
- Accepted by: [`langPackDifference`](/reference/telegram/types/base/lang-pack-difference/)
- Returned by: [`langpack.getStrings()`](/reference/telegram/functions/langpack/get-strings/)

[Schema sources](/reference/telegram/#provenance)
