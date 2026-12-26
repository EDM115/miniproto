# messages.getPeerDialogs()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-peer-dialogs/

## Signature

```tl
messages.getPeerDialogs#e470bcfd peers:Vector<InputDialogPeer> = messages.PeerDialogs;
```

## Result type

`messages.PeerDialogs`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| peers | Vector<InputDialogPeer> | — | — |  |

## Python binding

```python
from miniproto.raw.functions import MessagesGetPeerDialogs
```

Public access: `miniproto.raw.functions.MessagesGetPeerDialogs`.

## Result family

[`messages.PeerDialogs`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-peer-dialogs.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`CHANNEL_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/channel-invalid.md) | The provided channel is invalid. |
| 400 | [`CHANNEL_PRIVATE`](https://edm115.github.io/miniproto/reference/telegram/errors/channel-private.md) | You haven't joined this channel/supergroup. |
| 400 | [`FROZEN_PARTICIPANT_MISSING`](https://edm115.github.io/miniproto/reference/telegram/errors/frozen-participant-missing.md) | The current account is [frozen](https://core.telegram.org/api/auth#frozen-accounts), and cannot access the specified peer. |
| 400 | [`INPUT_PEERS_EMPTY`](https://edm115.github.io/miniproto/reference/telegram/errors/input-peers-empty.md) | The specified peer array is empty. |
| 400 | [`MSG_ID_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/msg-id-invalid.md) | Invalid message ID provided. |
| 400 | [`PEER_ID_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/peer-id-invalid.md) | The provided peer id is invalid. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |
| 406 | [`CHANNEL_PRIVATE`](https://edm115.github.io/miniproto/reference/telegram/errors/channel-private-406.md) | You haven't joined this channel/supergroup. |

## Accepted types

[`InputDialogPeer`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-dialog-peer.md)
Known selected constructors: [`inputDialogPeer`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-dialog-peer.md), [`inputDialogPeerCommunity`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-dialog-peer-community.md), [`inputDialogPeerFolder`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-dialog-peer-folder.md)

## Returned types

[`messages.PeerDialogs`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-peer-dialogs.md)
Known selected constructors: [`messages.peerDialogs`](https://edm115.github.io/miniproto/reference/telegram/types/messages/peer-dialogs.md)

## Related methods

[`messages.getPinnedDialogs()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-pinned-dialogs.md), [`messages.markDialogUnread()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/mark-dialog-unread.md), [`messages.reorderPinnedDialogs()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/reorder-pinned-dialogs.md), [`messages.reorderPinnedSavedDialogs()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/reorder-pinned-saved-dialogs.md), [`messages.toggleDialogPin()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/toggle-dialog-pin.md), [`messages.toggleSavedDialogPin()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/toggle-saved-dialog-pin.md)

## Availability evidence

- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
