---
title: "channelParticipantBanned"
description: "Telegram type channelParticipantBanned returning ChannelParticipant."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "channelParticipantBanned"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0xd5f0ad91"
---

## Signature

```tl
channelParticipantBanned#d5f0ad91 flags:# left:flags.0?true peer:Peer kicked_by:long date:int banned_rights:ChatBannedRights rank:flags.2?string = ChannelParticipant;
```

## Result type

`ChannelParticipant`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| left | flags.0?true | flags.0 | — |  |
| peer | Peer | — | — |  |
| kicked_by | long | — | — |  |
| date | int | — | — |  |
| banned_rights | ChatBannedRights | — | — |  |
| rank | flags.2?string | flags.2 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| left | 0 | Controlled by `flags`; present when this bit is set. |
| rank | 2 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import ChannelParticipantBanned
```

Public access: `miniproto.raw.types.ChannelParticipantBanned`.

## Result family

[`ChannelParticipant`](/reference/telegram/types/results/channel-participant/)

## Relationships

- Result family: [`ChannelParticipant`](/reference/telegram/types/results/channel-participant/)
- Related constructors: [`channelParticipant`](/reference/telegram/types/base/channel-participant/), [`channelParticipantAdmin`](/reference/telegram/types/base/channel-participant-admin/), [`channelParticipantCreator`](/reference/telegram/types/base/channel-participant-creator/), [`channelParticipantLeft`](/reference/telegram/types/base/channel-participant-left/), [`channelParticipantSelf`](/reference/telegram/types/base/channel-participant-self/)
- Accepted by: [`channelAdminLogEventActionParticipantInvite`](/reference/telegram/types/base/channel-admin-log-event-action-participant-invite/), [`channelAdminLogEventActionParticipantSubExtend`](/reference/telegram/types/base/channel-admin-log-event-action-participant-sub-extend/), [`channelAdminLogEventActionParticipantToggleAdmin`](/reference/telegram/types/base/channel-admin-log-event-action-participant-toggle-admin/), [`channelAdminLogEventActionParticipantToggleBan`](/reference/telegram/types/base/channel-admin-log-event-action-participant-toggle-ban/), [`channels.channelParticipant`](/reference/telegram/types/channels/channel-participant/), [`channels.channelParticipants`](/reference/telegram/types/channels/channel-participants/), [`updateChannelParticipant`](/reference/telegram/types/base/update-channel-participant/)

[Schema sources](/reference/telegram/#provenance)
