---
title: "CALL_OCCUPY_FAILED"
description: "The call failed because the user is already making another call."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "500:CALL_OCCUPY_FAILED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The call failed because the user is already making another call.

## Error details

- code: 500
- parameterized: no
- mapped methods: [`phone.acceptCall()`](/reference/telegram/functions/phone/accept-call/), [`phone.discardCall()`](/reference/telegram/functions/phone/discard-call/)

## Python error class

```python
from miniproto.errors import CallOccupyFailed500
```

Public access: `miniproto.errors.CallOccupyFailed500`.

[Schema sources](/reference/telegram/#provenance)
