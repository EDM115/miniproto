---
title: "CALL_PROTOCOL_LAYER_INVALID"
description: "The specified protocol layer version range is invalid."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:CALL_PROTOCOL_LAYER_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The specified protocol layer version range is invalid.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`phone.acceptCall()`](/reference/telegram/functions/phone/accept-call/), [`phone.requestCall()`](/reference/telegram/functions/phone/request-call/)

## Python error class

```python
from miniproto.errors import CallProtocolLayerInvalid
```

Public access: `miniproto.errors.CallProtocolLayerInvalid`.

[Schema sources](/reference/telegram/#provenance)
