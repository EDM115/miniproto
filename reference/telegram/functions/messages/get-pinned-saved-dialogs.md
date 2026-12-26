# messages.getPinnedSavedDialogs()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-pinned-saved-dialogs/

## Signature

```tl
messages.getPinnedSavedDialogs#d63d94e0 = messages.SavedDialogs;
```

## Result type

`messages.SavedDialogs`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| — | — | — | — | This declaration has no parameters. |

## Python binding

```python
from miniproto.raw.functions import MessagesGetPinnedSavedDialogs
```

Public access: `miniproto.raw.functions.MessagesGetPinnedSavedDialogs`.

## Result family

[`messages.SavedDialogs`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-saved-dialogs.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`messages.SavedDialogs`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-saved-dialogs.md)
Known selected constructors: [`messages.savedDialogs`](https://edm115.github.io/miniproto/reference/telegram/types/messages/saved-dialogs.md), [`messages.savedDialogsNotModified`](https://edm115.github.io/miniproto/reference/telegram/types/messages/saved-dialogs-not-modified.md), [`messages.savedDialogsSlice`](https://edm115.github.io/miniproto/reference/telegram/types/messages/saved-dialogs-slice.md)

## Related methods

[`messages.getSavedDialogs()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-saved-dialogs.md), [`messages.getSavedDialogsByID()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-saved-dialogs-by-id.md)

## Availability evidence

- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
