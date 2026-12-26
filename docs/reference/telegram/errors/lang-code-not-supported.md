---
title: "LANG_CODE_NOT_SUPPORTED"
description: "The specified language code is not supported."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:LANG_CODE_NOT_SUPPORTED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The specified language code is not supported.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`langpack.getLangPack()`](/reference/telegram/functions/langpack/get-lang-pack/), [`langpack.getLanguage()`](/reference/telegram/functions/langpack/get-language/), [`langpack.getStrings()`](/reference/telegram/functions/langpack/get-strings/)

## Python error class

```python
from miniproto.errors import LangCodeNotSupported
```

Public access: `miniproto.errors.LangCodeNotSupported`.

[Schema sources](/reference/telegram/#provenance)
