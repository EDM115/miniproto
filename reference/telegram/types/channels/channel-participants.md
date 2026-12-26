# channels.channelParticipants

Source: https://edm115.github.io/miniproto/reference/telegram/types/channels/channel-participants/

## Signature

```tl
channels.channelParticipants#9ab0feaf count:int participants:Vector<ChannelParticipant> chats:Vector<Chat> users:Vector<User> = channels.ChannelParticipants;
```

## Result type

`channels.ChannelParticipants`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| count | int | — | — |  |
| participants | Vector<ChannelParticipant> | — | — |  |
| chats | Vector<Chat> | — | — |  |
| users | Vector<User> | — | — |  |

## Python binding

```python
from miniproto.raw.types import ChannelsChannelParticipants
```

Public access: `miniproto.raw.types.ChannelsChannelParticipants`.

## Result family

[`channels.ChannelParticipants`](https://edm115.github.io/miniproto/reference/telegram/types/results/channels-channel-participants.md)

## Relationships

- Result family: [`channels.ChannelParticipants`](https://edm115.github.io/miniproto/reference/telegram/types/results/channels-channel-participants.md)
- Related constructors: [`channels.channelParticipantsNotModified`](https://edm115.github.io/miniproto/reference/telegram/types/channels/channel-participants-not-modified.md)
- Returned by: [`channels.getParticipants()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/get-participants.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
