# updates.channelDifferenceEmpty

Source: https://edm115.github.io/miniproto/reference/telegram/types/updates/channel-difference-empty/

## Signature

```tl
updates.channelDifferenceEmpty#3e11affb flags:# final:flags.0?true pts:int timeout:flags.1?int = updates.ChannelDifference;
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

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| final | 0 | Controlled by `flags`; present when this bit is set. |
| timeout | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import UpdatesChannelDifferenceEmpty
```

Public access: `miniproto.raw.types.UpdatesChannelDifferenceEmpty`.

## Result family

[`updates.ChannelDifference`](https://edm115.github.io/miniproto/reference/telegram/types/results/updates-channel-difference.md)

## Relationships

- Result family: [`updates.ChannelDifference`](https://edm115.github.io/miniproto/reference/telegram/types/results/updates-channel-difference.md)
- Related constructors: [`updates.channelDifference`](https://edm115.github.io/miniproto/reference/telegram/types/updates/channel-difference.md), [`updates.channelDifferenceTooLong`](https://edm115.github.io/miniproto/reference/telegram/types/updates/channel-difference-too-long.md)
- Returned by: [`updates.getChannelDifference()`](https://edm115.github.io/miniproto/reference/telegram/functions/updates/get-channel-difference.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
