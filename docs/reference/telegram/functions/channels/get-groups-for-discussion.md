---
title: "channels.getGroupsForDiscussion"
description: "Telegram function channels.getGroupsForDiscussion() returning messages.Chats."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "channels.getGroupsForDiscussion"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "channels"
layer: 238
schema_source: "tdlib"
constructor_id: "0xf5dad378"
---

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

[`messages.Chats`](/reference/telegram/types/results/messages-chats/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 401 | [`AUTH_KEY_UNREGISTERED`](/reference/telegram/errors/auth-key-unregistered/) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`messages.Chats`](/reference/telegram/types/results/messages-chats/)
Known selected constructors: [`messages.chats`](/reference/telegram/types/messages/chats/), [`messages.chatsSlice`](/reference/telegram/types/messages/chats-slice/)

## Related methods

[`channels.getAdminedPublicChannels()`](/reference/telegram/functions/channels/get-admined-public-channels/), [`channels.getChannelRecommendations()`](/reference/telegram/functions/channels/get-channel-recommendations/), [`channels.getChannels()`](/reference/telegram/functions/channels/get-channels/), [`channels.getLeftChannels()`](/reference/telegram/functions/channels/get-left-channels/), [`communities.getJoinedCommunities()`](/reference/telegram/functions/communities/get-joined-communities/), [`messages.getChats()`](/reference/telegram/functions/messages/get-chats/), [`messages.getCommonChats()`](/reference/telegram/functions/messages/get-common-chats/), [`stories.getChatsToSend()`](/reference/telegram/functions/stories/get-chats-to-send/)

## Availability evidence

- user only

[Schema sources](/reference/telegram/#provenance)
