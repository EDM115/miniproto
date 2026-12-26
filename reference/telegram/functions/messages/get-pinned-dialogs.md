# messages.getPinnedDialogs()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-pinned-dialogs/

## Signature

```tl
messages.getPinnedDialogs#d6b94df2 folder_id:int = messages.PeerDialogs;
```

## Result type

`messages.PeerDialogs`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| folder_id | int | — | — |  |

## Python binding

```python
from miniproto.raw.functions import MessagesGetPinnedDialogs
```

Public access: `miniproto.raw.functions.MessagesGetPinnedDialogs`.

## Result family

[`messages.PeerDialogs`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-peer-dialogs.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`FOLDER_ID_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/folder-id-invalid.md) | Invalid folder ID. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`messages.PeerDialogs`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-peer-dialogs.md)
Known selected constructors: [`messages.peerDialogs`](https://edm115.github.io/miniproto/reference/telegram/types/messages/peer-dialogs.md)

## Related methods

[`messages.getPeerDialogs()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-peer-dialogs.md)

## Availability evidence

- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
