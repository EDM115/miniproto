# channelParticipantCreator

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/channel-participant-creator/

## Signature

```tl
channelParticipantCreator#2fe601d3 flags:# user_id:long admin_rights:ChatAdminRights rank:flags.0?string = ChannelParticipant;
```

## Result type

`ChannelParticipant`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| user_id | long | — | — |  |
| admin_rights | ChatAdminRights | — | — |  |
| rank | flags.0?string | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| rank | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import ChannelParticipantCreator
```

Public access: `miniproto.raw.types.ChannelParticipantCreator`.

## Result family

[`ChannelParticipant`](https://edm115.github.io/miniproto/reference/telegram/types/results/channel-participant.md)

## Relationships

- Result family: [`ChannelParticipant`](https://edm115.github.io/miniproto/reference/telegram/types/results/channel-participant.md)
- Related constructors: [`channelParticipant`](https://edm115.github.io/miniproto/reference/telegram/types/base/channel-participant.md), [`channelParticipantAdmin`](https://edm115.github.io/miniproto/reference/telegram/types/base/channel-participant-admin.md), [`channelParticipantBanned`](https://edm115.github.io/miniproto/reference/telegram/types/base/channel-participant-banned.md), [`channelParticipantLeft`](https://edm115.github.io/miniproto/reference/telegram/types/base/channel-participant-left.md), [`channelParticipantSelf`](https://edm115.github.io/miniproto/reference/telegram/types/base/channel-participant-self.md)
- Accepted by: [`channelAdminLogEventActionParticipantInvite`](https://edm115.github.io/miniproto/reference/telegram/types/base/channel-admin-log-event-action-participant-invite.md), [`channelAdminLogEventActionParticipantSubExtend`](https://edm115.github.io/miniproto/reference/telegram/types/base/channel-admin-log-event-action-participant-sub-extend.md), [`channelAdminLogEventActionParticipantToggleAdmin`](https://edm115.github.io/miniproto/reference/telegram/types/base/channel-admin-log-event-action-participant-toggle-admin.md), [`channelAdminLogEventActionParticipantToggleBan`](https://edm115.github.io/miniproto/reference/telegram/types/base/channel-admin-log-event-action-participant-toggle-ban.md), [`channels.channelParticipant`](https://edm115.github.io/miniproto/reference/telegram/types/channels/channel-participant.md), [`channels.channelParticipants`](https://edm115.github.io/miniproto/reference/telegram/types/channels/channel-participants.md), [`updateChannelParticipant`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-channel-participant.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
