# updates.channelDifference

Source: https://edm115.github.io/miniproto/reference/telegram/types/updates/channel-difference/

## Signature

```tl
updates.channelDifference#d29de13d flags:# final:flags.0?true pts:int timeout:flags.1?int topics:flags.2?Vector<ForumTopic> new_messages:Vector<Message> other_updates:Vector<Update> chats:Vector<Chat> users:Vector<User> = updates.ChannelDifference;
```

## Result type

`updates.ChannelDifference`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| final | flags.0?true | flags.0 | — |  |
| pts | int | — | — |  |
| timeout | flags.1?int | flags.1 | — |  |
| topics | flags.2?Vector<ForumTopic> | flags.2 | — |  |
| new_messages | Vector<Message> | — | — |  |
| other_updates | Vector<Update> | — | — |  |
| chats | Vector<Chat> | — | — |  |
| users | Vector<User> | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| final | 0 | Controlled by `flags`; present when this bit is set. |
| timeout | 1 | Controlled by `flags`; present when this bit is set. |
| topics | 2 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import UpdatesChannelDifference
```

Public access: `miniproto.raw.types.UpdatesChannelDifference`.

## Result family

[`updates.ChannelDifference`](https://edm115.github.io/miniproto/reference/telegram/types/results/updates-channel-difference.md)

## Relationships

- Result family: [`updates.ChannelDifference`](https://edm115.github.io/miniproto/reference/telegram/types/results/updates-channel-difference.md)
- Related constructors: [`updates.channelDifferenceEmpty`](https://edm115.github.io/miniproto/reference/telegram/types/updates/channel-difference-empty.md), [`updates.channelDifferenceTooLong`](https://edm115.github.io/miniproto/reference/telegram/types/updates/channel-difference-too-long.md)
- Returned by: [`updates.getChannelDifference()`](https://edm115.github.io/miniproto/reference/telegram/functions/updates/get-channel-difference.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
