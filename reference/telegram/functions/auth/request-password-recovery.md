# auth.requestPasswordRecovery()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/auth/request-password-recovery/

## Signature

```tl
auth.requestPasswordRecovery#d897bc66 = auth.PasswordRecovery;
```

## Result type

`auth.PasswordRecovery`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| — | — | — | — | This declaration has no parameters. |

## Python binding

```python
from miniproto.raw.functions import AuthRequestPasswordRecovery
```

Public access: `miniproto.raw.functions.AuthRequestPasswordRecovery`.

## Result family

[`auth.PasswordRecovery`](https://edm115.github.io/miniproto/reference/telegram/types/results/auth-password-recovery.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`PASSWORD_EMPTY`](https://edm115.github.io/miniproto/reference/telegram/errors/password-empty.md) | The provided password is empty. |
| 400 | [`PASSWORD_RECOVERY_NA`](https://edm115.github.io/miniproto/reference/telegram/errors/password-recovery-na.md) | No email was set, can't recover password via email. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`auth.PasswordRecovery`](https://edm115.github.io/miniproto/reference/telegram/types/results/auth-password-recovery.md)
Known selected constructors: [`auth.passwordRecovery`](https://edm115.github.io/miniproto/reference/telegram/types/auth/password-recovery.md)

## Availability evidence

- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
