# account.getAutoDownloadSettings()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/account/get-auto-download-settings/

## Signature

```tl
account.getAutoDownloadSettings#56da0b3f = account.AutoDownloadSettings;
```

## Result type

`account.AutoDownloadSettings`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| — | — | — | — | This declaration has no parameters. |

## Python binding

```python
from miniproto.raw.functions import AccountGetAutoDownloadSettings
```

Public access: `miniproto.raw.functions.AccountGetAutoDownloadSettings`.

## Result family

[`account.AutoDownloadSettings`](https://edm115.github.io/miniproto/reference/telegram/types/results/account-auto-download-settings.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`account.AutoDownloadSettings`](https://edm115.github.io/miniproto/reference/telegram/types/results/account-auto-download-settings.md)
Known selected constructors: [`account.autoDownloadSettings`](https://edm115.github.io/miniproto/reference/telegram/types/account/auto-download-settings.md)

## Availability evidence

- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
