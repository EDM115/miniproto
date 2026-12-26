# account.setGlobalPrivacySettings()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/account/set-global-privacy-settings/

## Signature

```tl
account.setGlobalPrivacySettings#1edaaac2 settings:GlobalPrivacySettings = GlobalPrivacySettings;
```

## Result type

`GlobalPrivacySettings`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| settings | GlobalPrivacySettings | — | — |  |

## Python binding

```python
from miniproto.raw.functions import AccountSetGlobalPrivacySettings
```

Public access: `miniproto.raw.functions.AccountSetGlobalPrivacySettings`.

## Result family

[`GlobalPrivacySettings`](https://edm115.github.io/miniproto/reference/telegram/types/results/global-privacy-settings.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`AUTOARCHIVE_NOT_AVAILABLE`](https://edm115.github.io/miniproto/reference/telegram/errors/autoarchive-not-available.md) | The autoarchive setting is not available at this time: please check the value of the [autoarchive_setting_available field in client config &raquo;](https://core.telegram.org/api/config#client-configuration) before calling this method. |
| 400 | [`BUSINESS_CONNECTION_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-invalid.md) | The `connection_id` passed to the wrapping [invokeWithBusinessConnection](https://core.telegram.org/api/business) call is invalid. |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |
| 403 | [`BOT_ACCESS_FORBIDDEN`](https://edm115.github.io/miniproto/reference/telegram/errors/bot-access-forbidden.md) | The specified method *can* be used over a [business connection](https://core.telegram.org/api/bots/connected-business-bots) for some operations, but the specified query attempted an operation that is not allowed over a business connection. |
| 403 | [`PREMIUM_ACCOUNT_REQUIRED`](https://edm115.github.io/miniproto/reference/telegram/errors/premium-account-required-403.md) | A premium account is required to execute this action. |

## Accepted types

[`GlobalPrivacySettings`](https://edm115.github.io/miniproto/reference/telegram/types/results/global-privacy-settings.md)
Known selected constructors: [`globalPrivacySettings`](https://edm115.github.io/miniproto/reference/telegram/types/base/global-privacy-settings.md)

## Returned types

[`GlobalPrivacySettings`](https://edm115.github.io/miniproto/reference/telegram/types/results/global-privacy-settings.md)
Known selected constructors: [`globalPrivacySettings`](https://edm115.github.io/miniproto/reference/telegram/types/base/global-privacy-settings.md)

## Related methods

[`account.getGlobalPrivacySettings()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/get-global-privacy-settings.md)

## Availability evidence

- business supported
- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
