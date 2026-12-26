# updates.channelDifferenceTooLong

Source: https://edm115.github.io/miniproto/reference/telegram/types/updates/channel-difference-too-long/

## Signature

```tl
updates.channelDifferenceTooLong#15b37781 flags:# final:flags.0?true timeout:flags.1?int topics:flags.2?Vector<ForumTopic> dialog:Dialog messages:Vector<Message> chats:Vector<Chat> users:Vector<User> = updates.ChannelDifference;
```

## Result type

`updates.ChannelDifference`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| final | flags.0?true | flags.0 | — |  |
| timeout | flags.1?int | flags.1 | — |  |
| topics | flags.2?Vector<ForumTopic> | flags.2 | — |  |
| dialog | Dialog | — | — |  |
| messages | Vector<Message> | — | — |  |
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
from miniproto.raw.types import UpdatesChannelDifferenceTooLong
```

Public access: `miniproto.raw.types.UpdatesChannelDifferenceTooLong`.

## Result family

[`updates.ChannelDifference`](https://edm115.github.io/miniproto/reference/telegram/types/results/updates-channel-difference.md)

## Relationships

- Result family: [`updates.ChannelDifference`](https://edm115.github.io/miniproto/reference/telegram/types/results/updates-channel-difference.md)
- Related constructors: [`updates.channelDifference`](https://edm115.github.io/miniproto/reference/telegram/types/updates/channel-difference.md), [`updates.channelDifferenceEmpty`](https://edm115.github.io/miniproto/reference/telegram/types/updates/channel-difference-empty.md)
- Returned by: [`updates.getChannelDifference()`](https://edm115.github.io/miniproto/reference/telegram/functions/updates/get-channel-difference.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
