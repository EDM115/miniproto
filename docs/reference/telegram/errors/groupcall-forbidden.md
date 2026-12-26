---
title: "GROUPCALL_FORBIDDEN"
description: "The specified group call cannot be used in this context."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:GROUPCALL_FORBIDDEN"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The specified group call cannot be used in this context.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`phone.editGroupCallParticipant()`](/reference/telegram/functions/phone/edit-group-call-participant/)

## Python error class

```python
from miniproto.errors import GroupcallForbidden
```

Public access: `miniproto.errors.GroupcallForbidden`.

[Schema sources](/reference/telegram/#provenance)
