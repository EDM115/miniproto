---
title: "channelParticipantsSearch"
description: "Telegram type channelParticipantsSearch returning ChannelParticipantsFilter."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "channelParticipantsSearch"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x0656ac4b"
---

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

[`ChannelParticipantsFilter`](/reference/telegram/types/results/channel-participants-filter/)

## Relationships

- Result family: [`ChannelParticipantsFilter`](/reference/telegram/types/results/channel-participants-filter/)
- Related constructors: [`channelParticipantsAdmins`](/reference/telegram/types/base/channel-participants-admins/), [`channelParticipantsBanned`](/reference/telegram/types/base/channel-participants-banned/), [`channelParticipantsBots`](/reference/telegram/types/base/channel-participants-bots/), [`channelParticipantsContacts`](/reference/telegram/types/base/channel-participants-contacts/), [`channelParticipantsKicked`](/reference/telegram/types/base/channel-participants-kicked/), [`channelParticipantsMentions`](/reference/telegram/types/base/channel-participants-mentions/), [`channelParticipantsRecent`](/reference/telegram/types/base/channel-participants-recent/)
- Accepted by: [`channels.getParticipants()`](/reference/telegram/functions/channels/get-participants/)

[Schema sources](/reference/telegram/#provenance)
