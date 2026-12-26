---
title: "messages.chatsSlice"
description: "Telegram type messages.chatsSlice returning messages.Chats."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "messages.chatsSlice"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0x9cd81144"
---

## Signature

```tl
messages.chatsSlice#9cd81144 count:int chats:Vector<Chat> = messages.Chats;
```

## Result type

`messages.Chats`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| count | int | — | — |  |
| chats | Vector<Chat> | — | — |  |

## Python binding

```python
from miniproto.raw.types import MessagesChatsSlice
```

Public access: `miniproto.raw.types.MessagesChatsSlice`.

## Result family

[`messages.Chats`](/reference/telegram/types/results/messages-chats/)

## Relationships

- Result family: [`messages.Chats`](/reference/telegram/types/results/messages-chats/)
- Related constructors: [`messages.chats`](/reference/telegram/types/messages/chats/)
- Returned by: [`channels.getAdminedPublicChannels()`](/reference/telegram/functions/channels/get-admined-public-channels/), [`channels.getChannelRecommendations()`](/reference/telegram/functions/channels/get-channel-recommendations/), [`channels.getChannels()`](/reference/telegram/functions/channels/get-channels/), [`channels.getGroupsForDiscussion()`](/reference/telegram/functions/channels/get-groups-for-discussion/), [`channels.getLeftChannels()`](/reference/telegram/functions/channels/get-left-channels/), [`communities.getJoinedCommunities()`](/reference/telegram/functions/communities/get-joined-communities/), [`messages.getChats()`](/reference/telegram/functions/messages/get-chats/), [`messages.getCommonChats()`](/reference/telegram/functions/messages/get-common-chats/), [`stories.getChatsToSend()`](/reference/telegram/functions/stories/get-chats-to-send/)

[Schema sources](/reference/telegram/#provenance)
