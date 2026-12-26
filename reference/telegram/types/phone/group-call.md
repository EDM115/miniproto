# phone.groupCall

Source: https://edm115.github.io/miniproto/reference/telegram/types/phone/group-call/

## Signature

```tl
phone.groupCall#9e727aad call:GroupCall participants:Vector<GroupCallParticipant> participants_next_offset:string chats:Vector<Chat> users:Vector<User> = phone.GroupCall;
```

## Result type

`phone.GroupCall`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| call | GroupCall | — | — |  |
| participants | Vector<GroupCallParticipant> | — | — |  |
| participants_next_offset | string | — | — |  |
| chats | Vector<Chat> | — | — |  |
| users | Vector<User> | — | — |  |

## Python binding

```python
from miniproto.raw.types import PhoneGroupCall
```

Public access: `miniproto.raw.types.PhoneGroupCall`.

## Result family

[`phone.GroupCall`](https://edm115.github.io/miniproto/reference/telegram/types/results/phone-group-call.md)

## Relationships

- Result family: [`phone.GroupCall`](https://edm115.github.io/miniproto/reference/telegram/types/results/phone-group-call.md)
- Returned by: [`phone.getGroupCall()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/get-group-call.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
