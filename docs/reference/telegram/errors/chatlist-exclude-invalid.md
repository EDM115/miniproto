---
title: "CHATLIST_EXCLUDE_INVALID"
description: "The specified `exclude_peers` are invalid."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:CHATLIST_EXCLUDE_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The specified `exclude_peers` are invalid.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.updateDialogFilter()`](/reference/telegram/functions/messages/update-dialog-filter/)

## Python error class

```python
from miniproto.errors import ChatlistExcludeInvalid
```

Public access: `miniproto.errors.ChatlistExcludeInvalid`.

[Schema sources](/reference/telegram/#provenance)
