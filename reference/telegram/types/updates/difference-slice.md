# updates.differenceSlice

Source: https://edm115.github.io/miniproto/reference/telegram/types/updates/difference-slice/

## Signature

```tl
updates.differenceSlice#07c52f53 flags:# topics:flags.0?Vector<ForumTopic> new_messages:Vector<Message> new_encrypted_messages:Vector<EncryptedMessage> other_updates:Vector<Update> chats:Vector<Chat> users:Vector<User> intermediate_state:updates.State = updates.Difference;
```

## Result type

`updates.Difference`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| topics | flags.0?Vector<ForumTopic> | flags.0 | — |  |
| new_messages | Vector<Message> | — | — |  |
| new_encrypted_messages | Vector<EncryptedMessage> | — | — |  |
| other_updates | Vector<Update> | — | — |  |
| chats | Vector<Chat> | — | — |  |
| users | Vector<User> | — | — |  |
| intermediate_state | updates.State | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| topics | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import UpdatesDifferenceSlice
```

Public access: `miniproto.raw.types.UpdatesDifferenceSlice`.

## Result family

[`updates.Difference`](https://edm115.github.io/miniproto/reference/telegram/types/results/updates-difference.md)

## Relationships

- Result family: [`updates.Difference`](https://edm115.github.io/miniproto/reference/telegram/types/results/updates-difference.md)
- Related constructors: [`updates.difference`](https://edm115.github.io/miniproto/reference/telegram/types/updates/difference.md), [`updates.differenceEmpty`](https://edm115.github.io/miniproto/reference/telegram/types/updates/difference-empty.md), [`updates.differenceTooLong`](https://edm115.github.io/miniproto/reference/telegram/types/updates/difference-too-long.md)
- Returned by: [`updates.getDifference()`](https://edm115.github.io/miniproto/reference/telegram/functions/updates/get-difference.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
