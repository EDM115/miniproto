---
title: "langPackLanguage"
description: "Telegram type langPackLanguage returning LangPackLanguage."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "langPackLanguage"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0xeeca5ce3"
---

## Signature

```tl
langPackLanguage#eeca5ce3 flags:# official:flags.0?true rtl:flags.2?true beta:flags.3?true name:string native_name:string lang_code:string base_lang_code:flags.1?string plural_code:string strings_count:int translated_count:int translations_url:string = LangPackLanguage;
```

## Result type

`LangPackLanguage`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| official | flags.0?true | flags.0 | — |  |
| rtl | flags.2?true | flags.2 | — |  |
| beta | flags.3?true | flags.3 | — |  |
| name | string | — | — |  |
| native_name | string | — | — |  |
| lang_code | string | — | — |  |
| base_lang_code | flags.1?string | flags.1 | — |  |
| plural_code | string | — | — |  |
| strings_count | int | — | — |  |
| translated_count | int | — | — |  |
| translations_url | string | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| official | 0 | Controlled by `flags`; present when this bit is set. |
| rtl | 2 | Controlled by `flags`; present when this bit is set. |
| beta | 3 | Controlled by `flags`; present when this bit is set. |
| base_lang_code | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import LangPackLanguage
```

Public access: `miniproto.raw.types.LangPackLanguage`.

## Result family

[`LangPackLanguage`](/reference/telegram/types/results/lang-pack-language/)

## Relationships

- Result family: [`LangPackLanguage`](/reference/telegram/types/results/lang-pack-language/)
- Returned by: [`langpack.getLanguage()`](/reference/telegram/functions/langpack/get-language/), [`langpack.getLanguages()`](/reference/telegram/functions/langpack/get-languages/)

[Schema sources](/reference/telegram/#provenance)
