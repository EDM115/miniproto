# GROUPCALL_ALREADY_STARTED

Source: https://edm115.github.io/miniproto/reference/telegram/errors/groupcall-already-started/

The groupcall has already started, you can join directly using [phone.joinGroupCall](https://core.telegram.org/method/phone.joinGroupCall).

## Error details

- code: 403
- parameterized: no
- mapped methods: [`phone.startScheduledGroupCall()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/start-scheduled-group-call.md), [`phone.toggleGroupCallStartSubscription()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/toggle-group-call-start-subscription.md)

## Python error class

```python
from miniproto.errors import GroupcallAlreadyStarted
```

Public access: `miniproto.errors.GroupcallAlreadyStarted`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
