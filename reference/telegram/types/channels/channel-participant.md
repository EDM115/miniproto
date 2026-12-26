# channels.channelParticipant

Source: https://edm115.github.io/miniproto/reference/telegram/types/channels/channel-participant/

## Signature

```tl
channels.channelParticipant#dfb80317 participant:ChannelParticipant chats:Vector<Chat> users:Vector<User> = channels.ChannelParticipant;
```

## Result type

`channels.ChannelParticipant`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| participant | ChannelParticipant | — | — |  |
| chats | Vector<Chat> | — | — |  |
| users | Vector<User> | — | — |  |

## Python binding

```python
from miniproto.raw.types import ChannelsChannelParticipant
```

Public access: `miniproto.raw.types.ChannelsChannelParticipant`.

## Result family

[`channels.ChannelParticipant`](https://edm115.github.io/miniproto/reference/telegram/types/results/channels-channel-participant.md)

## Relationships

- Result family: [`channels.ChannelParticipant`](https://edm115.github.io/miniproto/reference/telegram/types/results/channels-channel-participant.md)
- Returned by: [`channels.getParticipant()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/get-participant.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
