# JOIN_AS_PEER_INVALID

Source: https://edm115.github.io/miniproto/reference/telegram/errors/join-as-peer-invalid/

The specified peer cannot be used to join a group call.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`phone.joinGroupCall()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/join-group-call.md), [`phone.saveDefaultGroupCallJoinAs()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/save-default-group-call-join-as.md)

## Python error class

```python
from miniproto.errors import JoinAsPeerInvalid
```

Public access: `miniproto.errors.JoinAsPeerInvalid`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
