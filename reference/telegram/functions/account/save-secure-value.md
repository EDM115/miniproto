# account.saveSecureValue()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/account/save-secure-value/

## Signature

```tl
account.saveSecureValue#899fe31d value:InputSecureValue secure_secret_id:long = SecureValue;
```

## Result type

`SecureValue`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| value | InputSecureValue | — | — |  |
| secure_secret_id | long | — | — |  |

## Python binding

```python
from miniproto.raw.functions import AccountSaveSecureValue
```

Public access: `miniproto.raw.functions.AccountSaveSecureValue`.

## Result family

[`SecureValue`](https://edm115.github.io/miniproto/reference/telegram/types/results/secure-value.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`PASSWORD_REQUIRED`](https://edm115.github.io/miniproto/reference/telegram/errors/password-required.md) | A [2FA password](https://core.telegram.org/api/srp) must be configured to use Telegram Passport. |
| 400 | [`SECURE_SECRET_REQUIRED`](https://edm115.github.io/miniproto/reference/telegram/errors/secure-secret-required.md) | A secure secret is required. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

[`InputSecureValue`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-secure-value.md)
Known selected constructors: [`inputSecureValue`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-secure-value.md)

## Returned types

[`SecureValue`](https://edm115.github.io/miniproto/reference/telegram/types/results/secure-value.md)
Known selected constructors: [`secureValue`](https://edm115.github.io/miniproto/reference/telegram/types/base/secure-value.md)

## Related methods

[`account.getAllSecureValues()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/get-all-secure-values.md), [`account.getSecureValue()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/get-secure-value.md)

## Availability evidence

- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
