# channelParticipantAdmin

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/channel-participant-admin/

## Signature

```tl
channelParticipantAdmin#34c3bb53 flags:# can_edit:flags.0?true self:flags.1?true user_id:long inviter_id:flags.1?long promoted_by:long date:int admin_rights:ChatAdminRights rank:flags.2?string = ChannelParticipant;
```

## Result type

`ChannelParticipant`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| can_edit | flags.0?true | flags.0 | — |  |
| self | flags.1?true | flags.1 | — |  |
| user_id | long | — | — |  |
| inviter_id | flags.1?long | flags.1 | — |  |
| promoted_by | long | — | — |  |
| date | int | — | — |  |
| admin_rights | ChatAdminRights | — | — |  |
| rank | flags.2?string | flags.2 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| can_edit | 0 | Controlled by `flags`; present when this bit is set. |
| self | 1 | Controlled by `flags`; present when this bit is set. |
| inviter_id | 1 | Controlled by `flags`; present when this bit is set. |
| rank | 2 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import ChannelParticipantAdmin
```

Public access: `miniproto.raw.types.ChannelParticipantAdmin`.

## Result family

[`ChannelParticipant`](https://edm115.github.io/miniproto/reference/telegram/types/results/channel-participant.md)

## Relationships

- Result family: [`ChannelParticipant`](https://edm115.github.io/miniproto/reference/telegram/types/results/channel-participant.md)
- Related constructors: [`channelParticipant`](https://edm115.github.io/miniproto/reference/telegram/types/base/channel-participant.md), [`channelParticipantBanned`](https://edm115.github.io/miniproto/reference/telegram/types/base/channel-participant-banned.md), [`channelParticipantCreator`](https://edm115.github.io/miniproto/reference/telegram/types/base/channel-participant-creator.md), [`channelParticipantLeft`](https://edm115.github.io/miniproto/reference/telegram/types/base/channel-participant-left.md), [`channelParticipantSelf`](https://edm115.github.io/miniproto/reference/telegram/types/base/channel-participant-self.md)
- Accepted by: [`channelAdminLogEventActionParticipantInvite`](https://edm115.github.io/miniproto/reference/telegram/types/base/channel-admin-log-event-action-participant-invite.md), [`channelAdminLogEventActionParticipantSubExtend`](https://edm115.github.io/miniproto/reference/telegram/types/base/channel-admin-log-event-action-participant-sub-extend.md), [`channelAdminLogEventActionParticipantToggleAdmin`](https://edm115.github.io/miniproto/reference/telegram/types/base/channel-admin-log-event-action-participant-toggle-admin.md), [`channelAdminLogEventActionParticipantToggleBan`](https://edm115.github.io/miniproto/reference/telegram/types/base/channel-admin-log-event-action-participant-toggle-ban.md), [`channels.channelParticipant`](https://edm115.github.io/miniproto/reference/telegram/types/channels/channel-participant.md), [`channels.channelParticipants`](https://edm115.github.io/miniproto/reference/telegram/types/channels/channel-participants.md), [`updateChannelParticipant`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-channel-participant.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
