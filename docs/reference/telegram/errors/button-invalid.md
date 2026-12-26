---
title: "BUTTON_INVALID"
description: "The specified button is invalid."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:BUTTON_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The specified button is invalid.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`bots.requestWebViewButton()`](/reference/telegram/functions/bots/request-web-view-button/), [`bots.setBotMenuButton()`](/reference/telegram/functions/bots/set-bot-menu-button/)

## Python error class

```python
from miniproto.errors import ButtonInvalid
```

Public access: `miniproto.errors.ButtonInvalid`.

[Schema sources](/reference/telegram/#provenance)
