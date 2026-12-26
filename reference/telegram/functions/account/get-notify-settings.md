# account.getNotifySettings()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/account/get-notify-settings/

## Signature

```tl
account.getNotifySettings#12b3ad31 peer:InputNotifyPeer = PeerNotifySettings;
```

## Result type

`PeerNotifySettings`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| peer | InputNotifyPeer | — | — |  |

## Python binding

```python
from miniproto.raw.functions import AccountGetNotifySettings
```

Public access: `miniproto.raw.functions.AccountGetNotifySettings`.

## Result family

[`PeerNotifySettings`](https://edm115.github.io/miniproto/reference/telegram/types/results/peer-notify-settings.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`CHANNEL_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/channel-invalid.md) | The provided channel is invalid. |
| 400 | [`CHANNEL_PRIVATE`](https://edm115.github.io/miniproto/reference/telegram/errors/channel-private.md) | You haven't joined this channel/supergroup. |
| 400 | [`PEER_ID_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/peer-id-invalid.md) | The provided peer id is invalid. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

[`InputNotifyPeer`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-notify-peer.md)
Known selected constructors: [`inputNotifyBroadcasts`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-notify-broadcasts.md), [`inputNotifyChats`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-notify-chats.md), [`inputNotifyCommunity`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-notify-community.md), [`inputNotifyForumTopic`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-notify-forum-topic.md), [`inputNotifyPeer`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-notify-peer.md), [`inputNotifyUsers`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-notify-users.md)

## Returned types

[`PeerNotifySettings`](https://edm115.github.io/miniproto/reference/telegram/types/results/peer-notify-settings.md)
Known selected constructors: [`peerNotifySettings`](https://edm115.github.io/miniproto/reference/telegram/types/base/peer-notify-settings.md)

## Related methods

[`account.getNotifyExceptions()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/get-notify-exceptions.md), [`account.updateNotifySettings()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/update-notify-settings.md)

## Availability evidence

- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
