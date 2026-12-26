# communities.getJoinedCommunities()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/communities/get-joined-communities/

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

[`messages.Chats`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-chats.md)

## RPC errors

No RPC errors are mapped to this method by the pinned error database.

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`messages.Chats`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-chats.md)
Known selected constructors: [`messages.chats`](https://edm115.github.io/miniproto/reference/telegram/types/messages/chats.md), [`messages.chatsSlice`](https://edm115.github.io/miniproto/reference/telegram/types/messages/chats-slice.md)

## Related methods

[`channels.getAdminedPublicChannels()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/get-admined-public-channels.md), [`channels.getChannelRecommendations()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/get-channel-recommendations.md), [`channels.getChannels()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/get-channels.md), [`channels.getGroupsForDiscussion()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/get-groups-for-discussion.md), [`channels.getLeftChannels()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/get-left-channels.md), [`messages.getChats()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-chats.md), [`messages.getCommonChats()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-common-chats.md), [`stories.getChatsToSend()`](https://edm115.github.io/miniproto/reference/telegram/functions/stories/get-chats-to-send.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
