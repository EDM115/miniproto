# channelMessagesFilter

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/channel-messages-filter/

## Signature

```tl
channelMessagesFilter#cd77d957 flags:# exclude_new_messages:flags.1?true ranges:Vector<MessageRange> = ChannelMessagesFilter;
```

## Result type

`ChannelMessagesFilter`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| exclude_new_messages | flags.1?true | flags.1 | — |  |
| ranges | Vector<MessageRange> | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| exclude_new_messages | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import ChannelMessagesFilter
```

Public access: `miniproto.raw.types.ChannelMessagesFilter`.

## Result family

[`ChannelMessagesFilter`](https://edm115.github.io/miniproto/reference/telegram/types/results/channel-messages-filter.md)

## Relationships

- Result family: [`ChannelMessagesFilter`](https://edm115.github.io/miniproto/reference/telegram/types/results/channel-messages-filter.md)
- Related constructors: [`channelMessagesFilterEmpty`](https://edm115.github.io/miniproto/reference/telegram/types/base/channel-messages-filter-empty.md)
- Accepted by: [`updates.getChannelDifference()`](https://edm115.github.io/miniproto/reference/telegram/functions/updates/get-channel-difference.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
