# groupCallParticipantVideo

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/group-call-participant-video/

## Signature

```tl
groupCallParticipantVideo#67753ac8 flags:# paused:flags.0?true endpoint:string source_groups:Vector<GroupCallParticipantVideoSourceGroup> audio_source:flags.1?int = GroupCallParticipantVideo;
```

## Result type

`GroupCallParticipantVideo`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| paused | flags.0?true | flags.0 | — |  |
| endpoint | string | — | — |  |
| source_groups | Vector<GroupCallParticipantVideoSourceGroup> | — | — |  |
| audio_source | flags.1?int | flags.1 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| paused | 0 | Controlled by `flags`; present when this bit is set. |
| audio_source | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import GroupCallParticipantVideo
```

Public access: `miniproto.raw.types.GroupCallParticipantVideo`.

## Result family

[`GroupCallParticipantVideo`](https://edm115.github.io/miniproto/reference/telegram/types/results/group-call-participant-video.md)

## Relationships

- Result family: [`GroupCallParticipantVideo`](https://edm115.github.io/miniproto/reference/telegram/types/results/group-call-participant-video.md)
- Accepted by: [`groupCallParticipant`](https://edm115.github.io/miniproto/reference/telegram/types/base/group-call-participant.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
