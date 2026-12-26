# GROUPCALL_SSRC_DUPLICATE_MUCH

Source: https://edm115.github.io/miniproto/reference/telegram/errors/groupcall-ssrc-duplicate-much/

The app needs to retry joining the group call with a new SSRC value.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`phone.joinGroupCall()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/join-group-call.md)

## Python error class

```python
from miniproto.errors import GroupcallSsrcDuplicateMuch
```

Public access: `miniproto.errors.GroupcallSsrcDuplicateMuch`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
