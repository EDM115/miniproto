---
title: "messages.chats"
description: "Telegram type messages.chats returning messages.Chats."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "messages.chats"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0x64ff9fd5"
---

## Signature

```tl
messages.chats#64ff9fd5 chats:Vector<Chat> = messages.Chats;
```

## Result type

`messages.Chats`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| chats | Vector<Chat> | — | — |  |

## Python binding

```python
from miniproto.raw.types import MessagesChats
```

Public access: `miniproto.raw.types.MessagesChats`.

## Result family

[`messages.Chats`](/reference/telegram/types/results/messages-chats/)

## Relationships

- Result family: [`messages.Chats`](/reference/telegram/types/results/messages-chats/)
- Related constructors: [`messages.chatsSlice`](/reference/telegram/types/messages/chats-slice/)
- Returned by: [`channels.getAdminedPublicChannels()`](/reference/telegram/functions/channels/get-admined-public-channels/), [`channels.getChannelRecommendations()`](/reference/telegram/functions/channels/get-channel-recommendations/), [`channels.getChannels()`](/reference/telegram/functions/channels/get-channels/), [`channels.getGroupsForDiscussion()`](/reference/telegram/functions/channels/get-groups-for-discussion/), [`channels.getLeftChannels()`](/reference/telegram/functions/channels/get-left-channels/), [`communities.getJoinedCommunities()`](/reference/telegram/functions/communities/get-joined-communities/), [`messages.getChats()`](/reference/telegram/functions/messages/get-chats/), [`messages.getCommonChats()`](/reference/telegram/functions/messages/get-common-chats/), [`stories.getChatsToSend()`](/reference/telegram/functions/stories/get-chats-to-send/)

[Schema sources](/reference/telegram/#provenance)
