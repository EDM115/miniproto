# account.updateWebBrowserSettings()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/account/update-web-browser-settings/

## Signature

```tl
account.updateWebBrowserSettings#9adf82fe flags:# open_external_browser:flags.0?true display_close_button:flags.1?true = account.WebBrowserSettings;
```

## Result type

`account.WebBrowserSettings`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| open_external_browser | flags.0?true | flags.0 | — |  |
| display_close_button | flags.1?true | flags.1 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| open_external_browser | 0 | Controlled by `flags`; present when this bit is set. |
| display_close_button | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.functions import AccountUpdateWebBrowserSettings
```

Public access: `miniproto.raw.functions.AccountUpdateWebBrowserSettings`.

## Result family

[`account.WebBrowserSettings`](https://edm115.github.io/miniproto/reference/telegram/types/results/account-web-browser-settings.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`account.WebBrowserSettings`](https://edm115.github.io/miniproto/reference/telegram/types/results/account-web-browser-settings.md)
Known selected constructors: [`account.webBrowserSettings`](https://edm115.github.io/miniproto/reference/telegram/types/account/web-browser-settings.md), [`account.webBrowserSettingsNotModified`](https://edm115.github.io/miniproto/reference/telegram/types/account/web-browser-settings-not-modified.md)

## Related methods

[`account.deleteWebBrowserSettingsExceptions()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/delete-web-browser-settings-exceptions.md), [`account.getWebBrowserSettings()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/get-web-browser-settings.md)

## Availability evidence

- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
