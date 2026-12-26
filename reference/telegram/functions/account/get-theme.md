# account.getTheme()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/account/get-theme/

## Signature

```tl
account.getTheme#3a5869ec format:string theme:InputTheme = Theme;
```

## Result type

`Theme`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| format | string | — | — |  |
| theme | InputTheme | — | — |  |

## Python binding

```python
from miniproto.raw.functions import AccountGetTheme
```

Public access: `miniproto.raw.functions.AccountGetTheme`.

## Result family

[`Theme`](https://edm115.github.io/miniproto/reference/telegram/types/results/theme.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`THEME_FORMAT_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/theme-format-invalid.md) | Invalid theme format provided. |
| 400 | [`THEME_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/theme-invalid.md) | Invalid theme provided. |
| 400 | [`THEME_SLUG_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/theme-slug-invalid.md) | The specified theme slug is invalid. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

[`InputTheme`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-theme.md)
Known selected constructors: [`inputTheme`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-theme.md), [`inputThemeSlug`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-theme-slug.md)

## Returned types

[`Theme`](https://edm115.github.io/miniproto/reference/telegram/types/results/theme.md)
Known selected constructors: [`theme`](https://edm115.github.io/miniproto/reference/telegram/types/base/theme.md)

## Related methods

[`account.createTheme()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/create-theme.md), [`account.installTheme()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/install-theme.md), [`account.saveTheme()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/save-theme.md), [`account.updateTheme()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/update-theme.md)

## Availability evidence

- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
