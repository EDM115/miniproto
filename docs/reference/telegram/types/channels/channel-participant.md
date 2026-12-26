---
title: "channels.channelParticipant"
description: "Telegram type channels.channelParticipant returning channels.ChannelParticipant."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "channels.channelParticipant"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "channels"
layer: 238
schema_source: "tdlib"
constructor_id: "0xdfb80317"
---

## Signature

```tl
channels.channelParticipant#dfb80317 participant:ChannelParticipant chats:Vector<Chat> users:Vector<User> = channels.ChannelParticipant;
```

## Result type

`channels.ChannelParticipant`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| participant | ChannelParticipant | — | — |  |
| chats | Vector<Chat> | — | — |  |
| users | Vector<User> | — | — |  |

## Python binding

```python
from miniproto.raw.types import ChannelsChannelParticipant
```

Public access: `miniproto.raw.types.ChannelsChannelParticipant`.

## Result family

[`channels.ChannelParticipant`](/reference/telegram/types/results/channels-channel-participant/)

## Relationships

- Result family: [`channels.ChannelParticipant`](/reference/telegram/types/results/channels-channel-participant/)
- Returned by: [`channels.getParticipant()`](/reference/telegram/functions/channels/get-participant/)

[Schema sources](/reference/telegram/#provenance)
