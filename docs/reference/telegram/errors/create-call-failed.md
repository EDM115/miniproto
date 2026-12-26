---
title: "CREATE_CALL_FAILED"
description: "An error occurred while creating the call."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:CREATE_CALL_FAILED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

An error occurred while creating the call.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`phone.createGroupCall()`](/reference/telegram/functions/phone/create-group-call/)

## Python error class

```python
from miniproto.errors import CreateCallFailed
```

Public access: `miniproto.errors.CreateCallFailed`.

[Schema sources](/reference/telegram/#provenance)
