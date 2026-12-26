# messages.searchEmojiStickerSets()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/messages/search-emoji-sticker-sets/

## Signature

```tl
messages.searchEmojiStickerSets#92b4494c flags:# exclude_featured:flags.0?true q:string hash:long = messages.FoundStickerSets;
```

## Result type

`messages.FoundStickerSets`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| exclude_featured | flags.0?true | flags.0 | — |  |
| q | string | — | — |  |
| hash | long | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| exclude_featured | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.functions import MessagesSearchEmojiStickerSets
```

Public access: `miniproto.raw.functions.MessagesSearchEmojiStickerSets`.

## Result family

[`messages.FoundStickerSets`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-found-sticker-sets.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`messages.FoundStickerSets`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-found-sticker-sets.md)
Known selected constructors: [`messages.foundStickerSets`](https://edm115.github.io/miniproto/reference/telegram/types/messages/found-sticker-sets.md), [`messages.foundStickerSetsNotModified`](https://edm115.github.io/miniproto/reference/telegram/types/messages/found-sticker-sets-not-modified.md)

## Related methods

[`messages.searchStickerSets()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/search-sticker-sets.md)

## Availability evidence

- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
