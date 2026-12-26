---
title: "GROUPCALL_CHANGE_FORBIDDEN"
description: "You cannot change this group call setting."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "403:GROUPCALL_CHANGE_FORBIDDEN"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

You cannot change this group call setting.

## Error details

- code: 403
- parameterized: no
- mapped methods: [`phone.toggleGroupCallSettings()`](/reference/telegram/functions/phone/toggle-group-call-settings/)

## Python error class

```python
from miniproto.errors import GroupcallChangeForbidden
```

Public access: `miniproto.errors.GroupcallChangeForbidden`.

[Schema sources](/reference/telegram/#provenance)
