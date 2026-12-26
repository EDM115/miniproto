---
title: "LANG_PACK_INVALID"
description: "The provided language pack is invalid."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:LANG_PACK_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The provided language pack is invalid.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`langpack.getDifference()`](/reference/telegram/functions/langpack/get-difference/), [`langpack.getLangPack()`](/reference/telegram/functions/langpack/get-lang-pack/), [`langpack.getLanguage()`](/reference/telegram/functions/langpack/get-language/), [`langpack.getLanguages()`](/reference/telegram/functions/langpack/get-languages/), [`langpack.getStrings()`](/reference/telegram/functions/langpack/get-strings/)

## Python error class

```python
from miniproto.errors import LangPackInvalid
```

Public access: `miniproto.errors.LangPackInvalid`.

[Schema sources](/reference/telegram/#provenance)
