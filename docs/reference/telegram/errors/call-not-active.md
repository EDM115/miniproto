---
title: "CALL_NOT_ACTIVE"
description: "The specified call is not active."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:CALL_NOT_ACTIVE"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The specified call is not active.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`phone.sendSignalingData()`](/reference/telegram/functions/phone/send-signaling-data/)

## Python error class

```python
from miniproto.errors import CallNotActive
```

Public access: `miniproto.errors.CallNotActive`.

[Schema sources](/reference/telegram/#provenance)
