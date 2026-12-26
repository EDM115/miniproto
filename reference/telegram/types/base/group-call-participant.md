# groupCallParticipant

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/group-call-participant/

## Signature

```tl
groupCallParticipant#2a3dc7ac flags:# muted:flags.0?true left:flags.1?true can_self_unmute:flags.2?true just_joined:flags.4?true versioned:flags.5?true min:flags.8?true muted_by_you:flags.9?true volume_by_admin:flags.10?true self:flags.12?true video_joined:flags.15?true peer:Peer date:int active_date:flags.3?int source:int volume:flags.7?int about:flags.11?string raise_hand_rating:flags.13?long video:flags.6?GroupCallParticipantVideo presentation:flags.14?GroupCallParticipantVideo paid_stars_total:flags.16?long = GroupCallParticipant;
```

## Result type

`GroupCallParticipant`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| muted | flags.0?true | flags.0 | — |  |
| left | flags.1?true | flags.1 | — |  |
| can_self_unmute | flags.2?true | flags.2 | — |  |
| just_joined | flags.4?true | flags.4 | — |  |
| versioned | flags.5?true | flags.5 | — |  |
| min | flags.8?true | flags.8 | — |  |
| muted_by_you | flags.9?true | flags.9 | — |  |
| volume_by_admin | flags.10?true | flags.10 | — |  |
| self | flags.12?true | flags.12 | — |  |
| video_joined | flags.15?true | flags.15 | — |  |
| peer | Peer | — | — |  |
| date | int | — | — |  |
| active_date | flags.3?int | flags.3 | — |  |
| source | int | — | — |  |
| volume | flags.7?int | flags.7 | — |  |
| about | flags.11?string | flags.11 | — |  |
| raise_hand_rating | flags.13?long | flags.13 | — |  |
| video | flags.6?GroupCallParticipantVideo | flags.6 | — |  |
| presentation | flags.14?GroupCallParticipantVideo | flags.14 | — |  |
| paid_stars_total | flags.16?long | flags.16 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| muted | 0 | Controlled by `flags`; present when this bit is set. |
| left | 1 | Controlled by `flags`; present when this bit is set. |
| can_self_unmute | 2 | Controlled by `flags`; present when this bit is set. |
| just_joined | 4 | Controlled by `flags`; present when this bit is set. |
| versioned | 5 | Controlled by `flags`; present when this bit is set. |
| min | 8 | Controlled by `flags`; present when this bit is set. |
| muted_by_you | 9 | Controlled by `flags`; present when this bit is set. |
| volume_by_admin | 10 | Controlled by `flags`; present when this bit is set. |
| self | 12 | Controlled by `flags`; present when this bit is set. |
| video_joined | 15 | Controlled by `flags`; present when this bit is set. |
| active_date | 3 | Controlled by `flags`; present when this bit is set. |
| volume | 7 | Controlled by `flags`; present when this bit is set. |
| about | 11 | Controlled by `flags`; present when this bit is set. |
| raise_hand_rating | 13 | Controlled by `flags`; present when this bit is set. |
| video | 6 | Controlled by `flags`; present when this bit is set. |
| presentation | 14 | Controlled by `flags`; present when this bit is set. |
| paid_stars_total | 16 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import GroupCallParticipant
```

Public access: `miniproto.raw.types.GroupCallParticipant`.

## Result family

[`GroupCallParticipant`](https://edm115.github.io/miniproto/reference/telegram/types/results/group-call-participant.md)

## Relationships

- Result family: [`GroupCallParticipant`](https://edm115.github.io/miniproto/reference/telegram/types/results/group-call-participant.md)
- Accepted by: [`channelAdminLogEventActionParticipantMute`](https://edm115.github.io/miniproto/reference/telegram/types/base/channel-admin-log-event-action-participant-mute.md), [`channelAdminLogEventActionParticipantUnmute`](https://edm115.github.io/miniproto/reference/telegram/types/base/channel-admin-log-event-action-participant-unmute.md), [`channelAdminLogEventActionParticipantVolume`](https://edm115.github.io/miniproto/reference/telegram/types/base/channel-admin-log-event-action-participant-volume.md), [`phone.groupCall`](https://edm115.github.io/miniproto/reference/telegram/types/phone/group-call.md), [`phone.groupParticipants`](https://edm115.github.io/miniproto/reference/telegram/types/phone/group-participants.md), [`updateGroupCallParticipants`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-group-call-participants.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
