---
title: "langPackStringPluralized"
description: "Telegram type langPackStringPluralized returning LangPackString."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "langPackStringPluralized"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x6c47ac9f"
---

## Signature

```tl
langPackStringPluralized#6c47ac9f flags:# key:string zero_value:flags.0?string one_value:flags.1?string two_value:flags.2?string few_value:flags.3?string many_value:flags.4?string other_value:string = LangPackString;
```

## Result type

`LangPackString`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| key | string | — | — |  |
| zero_value | flags.0?string | flags.0 | — |  |
| one_value | flags.1?string | flags.1 | — |  |
| two_value | flags.2?string | flags.2 | — |  |
| few_value | flags.3?string | flags.3 | — |  |
| many_value | flags.4?string | flags.4 | — |  |
| other_value | string | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| zero_value | 0 | Controlled by `flags`; present when this bit is set. |
| one_value | 1 | Controlled by `flags`; present when this bit is set. |
| two_value | 2 | Controlled by `flags`; present when this bit is set. |
| few_value | 3 | Controlled by `flags`; present when this bit is set. |
| many_value | 4 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import LangPackStringPluralized
```

Public access: `miniproto.raw.types.LangPackStringPluralized`.

## Result family

[`LangPackString`](/reference/telegram/types/results/lang-pack-string/)

## Relationships

- Result family: [`LangPackString`](/reference/telegram/types/results/lang-pack-string/)
- Related constructors: [`langPackString`](/reference/telegram/types/base/lang-pack-string/), [`langPackStringDeleted`](/reference/telegram/types/base/lang-pack-string-deleted/)
- Accepted by: [`langPackDifference`](/reference/telegram/types/base/lang-pack-difference/)
- Returned by: [`langpack.getStrings()`](/reference/telegram/functions/langpack/get-strings/)

[Schema sources](/reference/telegram/#provenance)
