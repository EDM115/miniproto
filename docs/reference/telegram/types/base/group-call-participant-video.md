---
title: "groupCallParticipantVideo"
description: "Telegram type groupCallParticipantVideo returning GroupCallParticipantVideo."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "groupCallParticipantVideo"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x67753ac8"
---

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

[`GroupCallParticipantVideo`](/reference/telegram/types/results/group-call-participant-video/)

## Relationships

- Result family: [`GroupCallParticipantVideo`](/reference/telegram/types/results/group-call-participant-video/)
- Accepted by: [`groupCallParticipant`](/reference/telegram/types/base/group-call-participant/)

[Schema sources](/reference/telegram/#provenance)
