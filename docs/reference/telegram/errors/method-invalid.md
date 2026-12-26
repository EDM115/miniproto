---
title: "METHOD_INVALID"
description: "The specified method is invalid."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:METHOD_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The specified method is invalid.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`bots.invokeWebViewCustomMethod()`](/reference/telegram/functions/bots/invoke-web-view-custom-method/), [`bots.sendCustomRequest()`](/reference/telegram/functions/bots/send-custom-request/), `messages.searchGifs` (unavailable in this API snapshot)

## Python error class

```python
from miniproto.errors import MethodInvalid
```

Public access: `miniproto.errors.MethodInvalid`.

[Schema sources](/reference/telegram/#provenance)
