# channels.getAdminedPublicChannels()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/channels/get-admined-public-channels/

## Signature

```tl
channels.getAdminedPublicChannels#f8b036af flags:# by_location:flags.0?true check_limit:flags.1?true for_personal:flags.2?true for_community_peer:flags.3?true = messages.Chats;
```

## Result type

`messages.Chats`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| by_location | flags.0?true | flags.0 | — |  |
| check_limit | flags.1?true | flags.1 | — |  |
| for_personal | flags.2?true | flags.2 | — |  |
| for_community_peer | flags.3?true | flags.3 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| by_location | 0 | Controlled by `flags`; present when this bit is set. |
| check_limit | 1 | Controlled by `flags`; present when this bit is set. |
| for_personal | 2 | Controlled by `flags`; present when this bit is set. |
| for_community_peer | 3 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.functions import ChannelsGetAdminedPublicChannels
```

Public access: `miniproto.raw.functions.ChannelsGetAdminedPublicChannels`.

## Result family

[`messages.Chats`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-chats.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`CHANNELS_ADMIN_LOCATED_TOO_MUCH`](https://edm115.github.io/miniproto/reference/telegram/errors/channels-admin-located-too-much.md) | The user has reached the limit of public geogroups. |
| 400 | [`CHANNELS_ADMIN_PUBLIC_TOO_MUCH`](https://edm115.github.io/miniproto/reference/telegram/errors/channels-admin-public-too-much.md) | You're admin of too many public channels, make some channels private to change the username of this channel. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`messages.Chats`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-chats.md)
Known selected constructors: [`messages.chats`](https://edm115.github.io/miniproto/reference/telegram/types/messages/chats.md), [`messages.chatsSlice`](https://edm115.github.io/miniproto/reference/telegram/types/messages/chats-slice.md)

## Related methods

[`channels.getChannelRecommendations()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/get-channel-recommendations.md), [`channels.getChannels()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/get-channels.md), [`channels.getGroupsForDiscussion()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/get-groups-for-discussion.md), [`channels.getLeftChannels()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/get-left-channels.md), [`communities.getJoinedCommunities()`](https://edm115.github.io/miniproto/reference/telegram/functions/communities/get-joined-communities.md), [`messages.getChats()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-chats.md), [`messages.getCommonChats()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-common-chats.md), [`stories.getChatsToSend()`](https://edm115.github.io/miniproto/reference/telegram/functions/stories/get-chats-to-send.md)

## Availability evidence

- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
