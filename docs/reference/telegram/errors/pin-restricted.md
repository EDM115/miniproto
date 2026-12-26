---
title: "PIN_RESTRICTED"
description: "You can't pin messages."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:PIN_RESTRICTED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

You can't pin messages.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.updatePinnedMessage()`](/reference/telegram/functions/messages/update-pinned-message/)

## Python error class

```python
from miniproto.errors import PinRestricted
```

Public access: `miniproto.errors.PinRestricted`.

[Schema sources](/reference/telegram/#provenance)
