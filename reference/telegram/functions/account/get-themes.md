# account.getThemes()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/account/get-themes/

## Signature

```tl
account.getThemes#7206e458 format:string hash:long = account.Themes;
```

## Result type

`account.Themes`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| format | string | — | — |  |
| hash | long | — | — |  |

## Python binding

```python
from miniproto.raw.functions import AccountGetThemes
```

Public access: `miniproto.raw.functions.AccountGetThemes`.

## Result family

[`account.Themes`](https://edm115.github.io/miniproto/reference/telegram/types/results/account-themes.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`account.Themes`](https://edm115.github.io/miniproto/reference/telegram/types/results/account-themes.md)
Known selected constructors: [`account.themes`](https://edm115.github.io/miniproto/reference/telegram/types/account/themes.md), [`account.themesNotModified`](https://edm115.github.io/miniproto/reference/telegram/types/account/themes-not-modified.md)

## Related methods

[`account.getChatThemes()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/get-chat-themes.md)

## Availability evidence

- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
