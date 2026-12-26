# channelParticipantSelf

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/channel-participant-self/

## Signature

```tl
channelParticipantSelf#a9478a1a flags:# via_request:flags.0?true user_id:long inviter_id:long date:int subscription_until_date:flags.1?int rank:flags.2?string = ChannelParticipant;
```

## Result type

`ChannelParticipant`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| via_request | flags.0?true | flags.0 | — |  |
| user_id | long | — | — |  |
| inviter_id | long | — | — |  |
| date | int | — | — |  |
| subscription_until_date | flags.1?int | flags.1 | — |  |
| rank | flags.2?string | flags.2 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| via_request | 0 | Controlled by `flags`; present when this bit is set. |
| subscription_until_date | 1 | Controlled by `flags`; present when this bit is set. |
| rank | 2 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import ChannelParticipantSelf
```

Public access: `miniproto.raw.types.ChannelParticipantSelf`.

## Result family

[`ChannelParticipant`](https://edm115.github.io/miniproto/reference/telegram/types/results/channel-participant.md)

## Relationships

- Result family: [`ChannelParticipant`](https://edm115.github.io/miniproto/reference/telegram/types/results/channel-participant.md)
- Related constructors: [`channelParticipant`](https://edm115.github.io/miniproto/reference/telegram/types/base/channel-participant.md), [`channelParticipantAdmin`](https://edm115.github.io/miniproto/reference/telegram/types/base/channel-participant-admin.md), [`channelParticipantBanned`](https://edm115.github.io/miniproto/reference/telegram/types/base/channel-participant-banned.md), [`channelParticipantCreator`](https://edm115.github.io/miniproto/reference/telegram/types/base/channel-participant-creator.md), [`channelParticipantLeft`](https://edm115.github.io/miniproto/reference/telegram/types/base/channel-participant-left.md)
- Accepted by: [`channelAdminLogEventActionParticipantInvite`](https://edm115.github.io/miniproto/reference/telegram/types/base/channel-admin-log-event-action-participant-invite.md), [`channelAdminLogEventActionParticipantSubExtend`](https://edm115.github.io/miniproto/reference/telegram/types/base/channel-admin-log-event-action-participant-sub-extend.md), [`channelAdminLogEventActionParticipantToggleAdmin`](https://edm115.github.io/miniproto/reference/telegram/types/base/channel-admin-log-event-action-participant-toggle-admin.md), [`channelAdminLogEventActionParticipantToggleBan`](https://edm115.github.io/miniproto/reference/telegram/types/base/channel-admin-log-event-action-participant-toggle-ban.md), [`channels.channelParticipant`](https://edm115.github.io/miniproto/reference/telegram/types/channels/channel-participant.md), [`channels.channelParticipants`](https://edm115.github.io/miniproto/reference/telegram/types/channels/channel-participants.md), [`updateChannelParticipant`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-channel-participant.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
