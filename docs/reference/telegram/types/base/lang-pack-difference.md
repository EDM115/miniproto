---
title: "langPackDifference"
description: "Telegram type langPackDifference returning LangPackDifference."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "langPackDifference"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0xf385c1f6"
---

## Signature

```tl
langPackDifference#f385c1f6 lang_code:string from_version:int version:int strings:Vector<LangPackString> = LangPackDifference;
```

## Result type

`LangPackDifference`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| lang_code | string | — | — |  |
| from_version | int | — | — |  |
| version | int | — | — |  |
| strings | Vector<LangPackString> | — | — |  |

## Python binding

```python
from miniproto.raw.types import LangPackDifference
```

Public access: `miniproto.raw.types.LangPackDifference`.

## Result family

[`LangPackDifference`](/reference/telegram/types/results/lang-pack-difference/)

## Relationships

- Result family: [`LangPackDifference`](/reference/telegram/types/results/lang-pack-difference/)
- Accepted by: [`updateLangPack`](/reference/telegram/types/base/update-lang-pack/)
- Returned by: [`langpack.getDifference()`](/reference/telegram/functions/langpack/get-difference/), [`langpack.getLangPack()`](/reference/telegram/functions/langpack/get-lang-pack/)

[Schema sources](/reference/telegram/#provenance)
