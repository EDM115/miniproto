# messages.getMyStickers()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-my-stickers/

## Signature

```tl
messages.getMyStickers#d0b5e1fc offset_id:long limit:int = messages.MyStickers;
```

## Result type

`messages.MyStickers`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| offset_id | long | — | — |  |
| limit | int | — | — |  |

## Python binding

```python
from miniproto.raw.functions import MessagesGetMyStickers
```

Public access: `miniproto.raw.functions.MessagesGetMyStickers`.

## Result family

[`messages.MyStickers`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-my-stickers.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`messages.MyStickers`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-my-stickers.md)
Known selected constructors: [`messages.myStickers`](https://edm115.github.io/miniproto/reference/telegram/types/messages/my-stickers.md)

## Availability evidence

- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
