---
title: "channelParticipantLeft"
description: "Telegram type channelParticipantLeft returning ChannelParticipant."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "channelParticipantLeft"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x1b03f006"
---

## Signature

```tl
channelParticipantLeft#1b03f006 peer:Peer = ChannelParticipant;
```

## Result type

`ChannelParticipant`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| peer | Peer | — | — |  |

## Python binding

```python
from miniproto.raw.types import ChannelParticipantLeft
```

Public access: `miniproto.raw.types.ChannelParticipantLeft`.

## Result family

[`ChannelParticipant`](/reference/telegram/types/results/channel-participant/)

## Relationships

- Result family: [`ChannelParticipant`](/reference/telegram/types/results/channel-participant/)
- Related constructors: [`channelParticipant`](/reference/telegram/types/base/channel-participant/), [`channelParticipantAdmin`](/reference/telegram/types/base/channel-participant-admin/), [`channelParticipantBanned`](/reference/telegram/types/base/channel-participant-banned/), [`channelParticipantCreator`](/reference/telegram/types/base/channel-participant-creator/), [`channelParticipantSelf`](/reference/telegram/types/base/channel-participant-self/)
- Accepted by: [`channelAdminLogEventActionParticipantInvite`](/reference/telegram/types/base/channel-admin-log-event-action-participant-invite/), [`channelAdminLogEventActionParticipantSubExtend`](/reference/telegram/types/base/channel-admin-log-event-action-participant-sub-extend/), [`channelAdminLogEventActionParticipantToggleAdmin`](/reference/telegram/types/base/channel-admin-log-event-action-participant-toggle-admin/), [`channelAdminLogEventActionParticipantToggleBan`](/reference/telegram/types/base/channel-admin-log-event-action-participant-toggle-ban/), [`channels.channelParticipant`](/reference/telegram/types/channels/channel-participant/), [`channels.channelParticipants`](/reference/telegram/types/channels/channel-participants/), [`updateChannelParticipant`](/reference/telegram/types/base/update-channel-participant/)

[Schema sources](/reference/telegram/#provenance)
