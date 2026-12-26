# messages.chatsSlice

Source: https://edm115.github.io/miniproto/reference/telegram/types/messages/chats-slice/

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

[`messages.Chats`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-chats.md)

## Relationships

- Result family: [`messages.Chats`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-chats.md)
- Related constructors: [`messages.chats`](https://edm115.github.io/miniproto/reference/telegram/types/messages/chats.md)
- Returned by: [`channels.getAdminedPublicChannels()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/get-admined-public-channels.md), [`channels.getChannelRecommendations()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/get-channel-recommendations.md), [`channels.getChannels()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/get-channels.md), [`channels.getGroupsForDiscussion()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/get-groups-for-discussion.md), [`channels.getLeftChannels()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/get-left-channels.md), [`communities.getJoinedCommunities()`](https://edm115.github.io/miniproto/reference/telegram/functions/communities/get-joined-communities.md), [`messages.getChats()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-chats.md), [`messages.getCommonChats()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-common-chats.md), [`stories.getChatsToSend()`](https://edm115.github.io/miniproto/reference/telegram/functions/stories/get-chats-to-send.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
