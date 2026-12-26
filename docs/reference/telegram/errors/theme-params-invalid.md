---
title: "THEME_PARAMS_INVALID"
description: "The specified `theme_params` field is invalid."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:THEME_PARAMS_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The specified `theme_params` field is invalid.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.requestAppWebView()`](/reference/telegram/functions/messages/request-app-web-view/), [`messages.requestWebView()`](/reference/telegram/functions/messages/request-web-view/)

## Python error class

```python
from miniproto.errors import ThemeParamsInvalid
```

Public access: `miniproto.errors.ThemeParamsInvalid`.

[Schema sources](/reference/telegram/#provenance)
