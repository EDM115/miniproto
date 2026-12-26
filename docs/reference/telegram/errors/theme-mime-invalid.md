---
title: "THEME_MIME_INVALID"
description: "The theme's MIME type is invalid."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:THEME_MIME_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The theme's MIME type is invalid.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`account.createTheme()`](/reference/telegram/functions/account/create-theme/), [`account.uploadTheme()`](/reference/telegram/functions/account/upload-theme/)

## Python error class

```python
from miniproto.errors import ThemeMimeInvalid
```

Public access: `miniproto.errors.ThemeMimeInvalid`.

[Schema sources](/reference/telegram/#provenance)
