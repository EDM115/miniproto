# messages.searchStickers()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/messages/search-stickers/

## Signature

```tl
messages.searchStickers#29b1c66a flags:# emojis:flags.0?true q:string emoticon:string lang_code:Vector<string> offset:int limit:int hash:long = messages.FoundStickers;
```

## Result type

`messages.FoundStickers`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| emojis | flags.0?true | flags.0 | — |  |
| q | string | — | — |  |
| emoticon | string | — | — |  |
| lang_code | Vector<string> | — | — |  |
| offset | int | — | — |  |
| limit | int | — | — |  |
| hash | long | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| emojis | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.functions import MessagesSearchStickers
```

Public access: `miniproto.raw.functions.MessagesSearchStickers`.

## Result family

[`messages.FoundStickers`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-found-stickers.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`messages.FoundStickers`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-found-stickers.md)
Known selected constructors: [`messages.foundStickers`](https://edm115.github.io/miniproto/reference/telegram/types/messages/found-stickers.md), [`messages.foundStickersNotModified`](https://edm115.github.io/miniproto/reference/telegram/types/messages/found-stickers-not-modified.md)

## Availability evidence

- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
