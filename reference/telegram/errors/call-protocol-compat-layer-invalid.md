# CALL_PROTOCOL_COMPAT_LAYER_INVALID

Source: https://edm115.github.io/miniproto/reference/telegram/errors/call-protocol-compat-layer-invalid/

The other side of the call does not support any of the VoIP protocols supported by the local client, as specified by the `protocol.layer` and `protocol.library_versions` fields.

## Error details

- code: 406
- parameterized: no
- mapped methods: [`phone.acceptCall()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/accept-call.md)

## Python error class

```python
from miniproto.errors import CallProtocolCompatLayerInvalid
```

Public access: `miniproto.errors.CallProtocolCompatLayerInvalid`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
