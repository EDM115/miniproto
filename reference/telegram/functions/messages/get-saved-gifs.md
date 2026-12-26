# messages.getSavedGifs()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-saved-gifs/

## Signature

```tl
messages.getSavedGifs#5cf09635 hash:long = messages.SavedGifs;
```

## Result type

`messages.SavedGifs`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| hash | long | — | — |  |

## Python binding

```python
from miniproto.raw.functions import MessagesGetSavedGifs
```

Public access: `miniproto.raw.functions.MessagesGetSavedGifs`.

## Result family

[`messages.SavedGifs`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-saved-gifs.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`messages.SavedGifs`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-saved-gifs.md)
Known selected constructors: [`messages.savedGifs`](https://edm115.github.io/miniproto/reference/telegram/types/messages/saved-gifs.md), [`messages.savedGifsNotModified`](https://edm115.github.io/miniproto/reference/telegram/types/messages/saved-gifs-not-modified.md)

## Availability evidence

- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
