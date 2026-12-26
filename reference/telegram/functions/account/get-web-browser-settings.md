# account.getWebBrowserSettings()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/account/get-web-browser-settings/

## Signature

```tl
account.getWebBrowserSettings#56655768 hash:long = account.WebBrowserSettings;
```

## Result type

`account.WebBrowserSettings`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| hash | long | — | — |  |

## Python binding

```python
from miniproto.raw.functions import AccountGetWebBrowserSettings
```

Public access: `miniproto.raw.functions.AccountGetWebBrowserSettings`.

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

[`account.deleteWebBrowserSettingsExceptions()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/delete-web-browser-settings-exceptions.md), [`account.updateWebBrowserSettings()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/update-web-browser-settings.md)

## Availability evidence

- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
