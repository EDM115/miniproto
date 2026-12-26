---
title: "THEME_INVALID"
description: "Invalid theme provided."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:THEME_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

Invalid theme provided.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`account.getTheme()`](/reference/telegram/functions/account/get-theme/), [`account.saveTheme()`](/reference/telegram/functions/account/save-theme/), [`account.updateTheme()`](/reference/telegram/functions/account/update-theme/)

## Python error class

```python
from miniproto.errors import ThemeInvalid
```

Public access: `miniproto.errors.ThemeInvalid`.

[Schema sources](/reference/telegram/#provenance)
