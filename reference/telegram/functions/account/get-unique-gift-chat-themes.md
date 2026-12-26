# account.getUniqueGiftChatThemes()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/account/get-unique-gift-chat-themes/

## Signature

```tl
account.getUniqueGiftChatThemes#e42ce9c9 offset:string limit:int hash:long = account.ChatThemes;
```

## Result type

`account.ChatThemes`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| offset | string | — | — |  |
| limit | int | — | — |  |
| hash | long | — | — |  |

## Python binding

```python
from miniproto.raw.functions import AccountGetUniqueGiftChatThemes
```

Public access: `miniproto.raw.functions.AccountGetUniqueGiftChatThemes`.

## Result family

[`account.ChatThemes`](https://edm115.github.io/miniproto/reference/telegram/types/results/account-chat-themes.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`account.ChatThemes`](https://edm115.github.io/miniproto/reference/telegram/types/results/account-chat-themes.md)
Known selected constructors: [`account.chatThemes`](https://edm115.github.io/miniproto/reference/telegram/types/account/chat-themes.md), [`account.chatThemesNotModified`](https://edm115.github.io/miniproto/reference/telegram/types/account/chat-themes-not-modified.md)

## Availability evidence

- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
