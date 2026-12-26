# messages.getOldFeaturedStickers()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-old-featured-stickers/

## Signature

```tl
messages.getOldFeaturedStickers#7ed094a1 offset:int limit:int hash:long = messages.FeaturedStickers;
```

## Result type

`messages.FeaturedStickers`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| offset | int | — | — |  |
| limit | int | — | — |  |
| hash | long | — | — |  |

## Python binding

```python
from miniproto.raw.functions import MessagesGetOldFeaturedStickers
```

Public access: `miniproto.raw.functions.MessagesGetOldFeaturedStickers`.

## Result family

[`messages.FeaturedStickers`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-featured-stickers.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`messages.FeaturedStickers`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-featured-stickers.md)
Known selected constructors: [`messages.featuredStickers`](https://edm115.github.io/miniproto/reference/telegram/types/messages/featured-stickers.md), [`messages.featuredStickersNotModified`](https://edm115.github.io/miniproto/reference/telegram/types/messages/featured-stickers-not-modified.md)

## Related methods

[`messages.getFeaturedEmojiStickers()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-featured-emoji-stickers.md), [`messages.getFeaturedStickers()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-featured-stickers.md)

## Availability evidence

- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
