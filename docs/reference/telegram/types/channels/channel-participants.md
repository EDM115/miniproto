---
title: "channels.channelParticipants"
description: "Telegram type channels.channelParticipants returning channels.ChannelParticipants."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "channels.channelParticipants"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "channels"
layer: 238
schema_source: "tdlib"
constructor_id: "0x9ab0feaf"
---

## Signature

```tl
channels.channelParticipants#9ab0feaf count:int participants:Vector<ChannelParticipant> chats:Vector<Chat> users:Vector<User> = channels.ChannelParticipants;
```

## Result type

`channels.ChannelParticipants`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| count | int | — | — |  |
| participants | Vector<ChannelParticipant> | — | — |  |
| chats | Vector<Chat> | — | — |  |
| users | Vector<User> | — | — |  |

## Python binding

```python
from miniproto.raw.types import ChannelsChannelParticipants
```

Public access: `miniproto.raw.types.ChannelsChannelParticipants`.

## Result family

[`channels.ChannelParticipants`](/reference/telegram/types/results/channels-channel-participants/)

## Relationships

- Result family: [`channels.ChannelParticipants`](/reference/telegram/types/results/channels-channel-participants/)
- Related constructors: [`channels.channelParticipantsNotModified`](/reference/telegram/types/channels/channel-participants-not-modified/)
- Returned by: [`channels.getParticipants()`](/reference/telegram/functions/channels/get-participants/)

[Schema sources](/reference/telegram/#provenance)
