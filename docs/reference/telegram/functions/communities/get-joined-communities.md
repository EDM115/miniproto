---
title: "communities.getJoinedCommunities"
description: "Telegram function communities.getJoinedCommunities() returning messages.Chats."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "communities.getJoinedCommunities"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "communities"
layer: 238
schema_source: "tdlib"
constructor_id: "0xa663e830"
---

## Signature

```tl
communities.getJoinedCommunities#a663e830 = messages.Chats;
```

## Result type

`messages.Chats`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| — | — | — | — | This declaration has no parameters. |

## Python binding

```python
from miniproto.raw.functions import CommunitiesGetJoinedCommunities
```

Public access: `miniproto.raw.functions.CommunitiesGetJoinedCommunities`.

## Result family

[`messages.Chats`](/reference/telegram/types/results/messages-chats/)

## RPC errors

No RPC errors are mapped to this method by the pinned error database.

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`messages.Chats`](/reference/telegram/types/results/messages-chats/)
Known selected constructors: [`messages.chats`](/reference/telegram/types/messages/chats/), [`messages.chatsSlice`](/reference/telegram/types/messages/chats-slice/)

## Related methods

[`channels.getAdminedPublicChannels()`](/reference/telegram/functions/channels/get-admined-public-channels/), [`channels.getChannelRecommendations()`](/reference/telegram/functions/channels/get-channel-recommendations/), [`channels.getChannels()`](/reference/telegram/functions/channels/get-channels/), [`channels.getGroupsForDiscussion()`](/reference/telegram/functions/channels/get-groups-for-discussion/), [`channels.getLeftChannels()`](/reference/telegram/functions/channels/get-left-channels/), [`messages.getChats()`](/reference/telegram/functions/messages/get-chats/), [`messages.getCommonChats()`](/reference/telegram/functions/messages/get-common-chats/), [`stories.getChatsToSend()`](/reference/telegram/functions/stories/get-chats-to-send/)

[Schema sources](/reference/telegram/#provenance)
