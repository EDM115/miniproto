# channels.getGroupsForDiscussion()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/channels/get-groups-for-discussion/

## Signature

```tl
channels.getGroupsForDiscussion#f5dad378 = messages.Chats;
```

## Result type

`messages.Chats`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| — | — | — | — | This declaration has no parameters. |

## Python binding

```python
from miniproto.raw.functions import ChannelsGetGroupsForDiscussion
```

Public access: `miniproto.raw.functions.ChannelsGetGroupsForDiscussion`.

## Result family

[`messages.Chats`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-chats.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`messages.Chats`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-chats.md)
Known selected constructors: [`messages.chats`](https://edm115.github.io/miniproto/reference/telegram/types/messages/chats.md), [`messages.chatsSlice`](https://edm115.github.io/miniproto/reference/telegram/types/messages/chats-slice.md)

## Related methods

[`channels.getAdminedPublicChannels()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/get-admined-public-channels.md), [`channels.getChannelRecommendations()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/get-channel-recommendations.md), [`channels.getChannels()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/get-channels.md), [`channels.getLeftChannels()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/get-left-channels.md), [`communities.getJoinedCommunities()`](https://edm115.github.io/miniproto/reference/telegram/functions/communities/get-joined-communities.md), [`messages.getChats()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-chats.md), [`messages.getCommonChats()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-common-chats.md), [`stories.getChatsToSend()`](https://edm115.github.io/miniproto/reference/telegram/functions/stories/get-chats-to-send.md)

## Availability evidence

- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
