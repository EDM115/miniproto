# phone.groupParticipants

Source: https://edm115.github.io/miniproto/reference/telegram/types/phone/group-participants/

## Signature

```tl
phone.groupParticipants#f47751b6 count:int participants:Vector<GroupCallParticipant> next_offset:string chats:Vector<Chat> users:Vector<User> version:int = phone.GroupParticipants;
```

## Result type

`phone.GroupParticipants`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| count | int | — | — |  |
| participants | Vector<GroupCallParticipant> | — | — |  |
| next_offset | string | — | — |  |
| chats | Vector<Chat> | — | — |  |
| users | Vector<User> | — | — |  |
| version | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import PhoneGroupParticipants
```

Public access: `miniproto.raw.types.PhoneGroupParticipants`.

## Result family

[`phone.GroupParticipants`](https://edm115.github.io/miniproto/reference/telegram/types/results/phone-group-participants.md)

## Relationships

- Result family: [`phone.GroupParticipants`](https://edm115.github.io/miniproto/reference/telegram/types/results/phone-group-participants.md)
- Returned by: [`phone.getGroupParticipants()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/get-group-participants.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
