# channelParticipantsMentions

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/channel-participants-mentions/

## Signature

```tl
channelParticipantsMentions#e04b5ceb flags:# q:flags.0?string top_msg_id:flags.1?int = ChannelParticipantsFilter;
```

## Result type

`ChannelParticipantsFilter`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| q | flags.0?string | flags.0 | — |  |
| top_msg_id | flags.1?int | flags.1 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| q | 0 | Controlled by `flags`; present when this bit is set. |
| top_msg_id | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import ChannelParticipantsMentions
```

Public access: `miniproto.raw.types.ChannelParticipantsMentions`.

## Result family

[`ChannelParticipantsFilter`](https://edm115.github.io/miniproto/reference/telegram/types/results/channel-participants-filter.md)

## Relationships

- Result family: [`ChannelParticipantsFilter`](https://edm115.github.io/miniproto/reference/telegram/types/results/channel-participants-filter.md)
- Related constructors: [`channelParticipantsAdmins`](https://edm115.github.io/miniproto/reference/telegram/types/base/channel-participants-admins.md), [`channelParticipantsBanned`](https://edm115.github.io/miniproto/reference/telegram/types/base/channel-participants-banned.md), [`channelParticipantsBots`](https://edm115.github.io/miniproto/reference/telegram/types/base/channel-participants-bots.md), [`channelParticipantsContacts`](https://edm115.github.io/miniproto/reference/telegram/types/base/channel-participants-contacts.md), [`channelParticipantsKicked`](https://edm115.github.io/miniproto/reference/telegram/types/base/channel-participants-kicked.md), [`channelParticipantsRecent`](https://edm115.github.io/miniproto/reference/telegram/types/base/channel-participants-recent.md), [`channelParticipantsSearch`](https://edm115.github.io/miniproto/reference/telegram/types/base/channel-participants-search.md)
- Accepted by: [`channels.getParticipants()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/get-participants.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
