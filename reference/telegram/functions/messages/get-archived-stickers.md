# messages.getArchivedStickers()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-archived-stickers/

## Signature

```tl
messages.getArchivedStickers#57f17692 flags:# masks:flags.0?true emojis:flags.1?true offset_id:long limit:int = messages.ArchivedStickers;
```

## Result type

`messages.ArchivedStickers`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| masks | flags.0?true | flags.0 | — |  |
| emojis | flags.1?true | flags.1 | — |  |
| offset_id | long | — | — |  |
| limit | int | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| masks | 0 | Controlled by `flags`; present when this bit is set. |
| emojis | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.functions import MessagesGetArchivedStickers
```

Public access: `miniproto.raw.functions.MessagesGetArchivedStickers`.

## Result family

[`messages.ArchivedStickers`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-archived-stickers.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`messages.ArchivedStickers`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-archived-stickers.md)
Known selected constructors: [`messages.archivedStickers`](https://edm115.github.io/miniproto/reference/telegram/types/messages/archived-stickers.md)

## Availability evidence

- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
