# messages.getRecentStickers()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-recent-stickers/

## Signature

```tl
messages.getRecentStickers#9da9403b flags:# attached:flags.0?true hash:long = messages.RecentStickers;
```

## Result type

`messages.RecentStickers`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| attached | flags.0?true | flags.0 | — |  |
| hash | long | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| attached | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.functions import MessagesGetRecentStickers
```

Public access: `miniproto.raw.functions.MessagesGetRecentStickers`.

## Result family

[`messages.RecentStickers`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-recent-stickers.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`messages.RecentStickers`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-recent-stickers.md)
Known selected constructors: [`messages.recentStickers`](https://edm115.github.io/miniproto/reference/telegram/types/messages/recent-stickers.md), [`messages.recentStickersNotModified`](https://edm115.github.io/miniproto/reference/telegram/types/messages/recent-stickers-not-modified.md)

## Availability evidence

- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
