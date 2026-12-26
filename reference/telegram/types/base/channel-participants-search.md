# channelParticipantsSearch

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/channel-participants-search/

## Signature

```tl
channelParticipantsSearch#0656ac4b q:string = ChannelParticipantsFilter;
```

## Result type

`ChannelParticipantsFilter`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| q | string | — | — |  |

## Python binding

```python
from miniproto.raw.types import ChannelParticipantsSearch
```

Public access: `miniproto.raw.types.ChannelParticipantsSearch`.

## Result family

[`ChannelParticipantsFilter`](https://edm115.github.io/miniproto/reference/telegram/types/results/channel-participants-filter.md)

## Relationships

- Result family: [`ChannelParticipantsFilter`](https://edm115.github.io/miniproto/reference/telegram/types/results/channel-participants-filter.md)
- Related constructors: [`channelParticipantsAdmins`](https://edm115.github.io/miniproto/reference/telegram/types/base/channel-participants-admins.md), [`channelParticipantsBanned`](https://edm115.github.io/miniproto/reference/telegram/types/base/channel-participants-banned.md), [`channelParticipantsBots`](https://edm115.github.io/miniproto/reference/telegram/types/base/channel-participants-bots.md), [`channelParticipantsContacts`](https://edm115.github.io/miniproto/reference/telegram/types/base/channel-participants-contacts.md), [`channelParticipantsKicked`](https://edm115.github.io/miniproto/reference/telegram/types/base/channel-participants-kicked.md), [`channelParticipantsMentions`](https://edm115.github.io/miniproto/reference/telegram/types/base/channel-participants-mentions.md), [`channelParticipantsRecent`](https://edm115.github.io/miniproto/reference/telegram/types/base/channel-participants-recent.md)
- Accepted by: [`channels.getParticipants()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/get-participants.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
