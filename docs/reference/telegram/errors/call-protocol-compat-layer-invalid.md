---
title: "CALL_PROTOCOL_COMPAT_LAYER_INVALID"
description: "The other side of the call does not support any of the VoIP protocols supported by the local client, as specified by the `protocol.layer` and `protocol.library_versions` fields."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "406:CALL_PROTOCOL_COMPAT_LAYER_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The other side of the call does not support any of the VoIP protocols supported by the local client, as specified by the `protocol.layer` and `protocol.library_versions` fields.

## Error details

- code: 406
- parameterized: no
- mapped methods: [`phone.acceptCall()`](/reference/telegram/functions/phone/accept-call/)

## Python error class

```python
from miniproto.errors import CallProtocolCompatLayerInvalid
```

Public access: `miniproto.errors.CallProtocolCompatLayerInvalid`.

[Schema sources](/reference/telegram/#provenance)
