# messages.getStickers()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-stickers/

## Signature

```tl
messages.getStickers#d5a5d3a1 emoticon:string hash:long = messages.Stickers;
```

## Result type

`messages.Stickers`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| emoticon | string | — | — |  |
| hash | long | — | — |  |

## Python binding

```python
from miniproto.raw.functions import MessagesGetStickers
```

Public access: `miniproto.raw.functions.MessagesGetStickers`.

## Result family

[`messages.Stickers`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-stickers.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`EMOTICON_EMPTY`](https://edm115.github.io/miniproto/reference/telegram/errors/emoticon-empty.md) | The emoji is empty. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`messages.Stickers`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-stickers.md)
Known selected constructors: [`messages.stickers`](https://edm115.github.io/miniproto/reference/telegram/types/messages/stickers.md), [`messages.stickersNotModified`](https://edm115.github.io/miniproto/reference/telegram/types/messages/stickers-not-modified.md)

## Availability evidence

- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
