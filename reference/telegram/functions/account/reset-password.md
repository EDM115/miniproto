# account.resetPassword()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/account/reset-password/

## Signature

```tl
account.resetPassword#9308ce1b = account.ResetPasswordResult;
```

## Result type

`account.ResetPasswordResult`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| — | — | — | — | This declaration has no parameters. |

## Python binding

```python
from miniproto.raw.functions import AccountResetPassword
```

Public access: `miniproto.raw.functions.AccountResetPassword`.

## Result family

[`account.ResetPasswordResult`](https://edm115.github.io/miniproto/reference/telegram/types/results/account-reset-password-result.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`PASSWORD_EMPTY`](https://edm115.github.io/miniproto/reference/telegram/errors/password-empty.md) | The provided password is empty. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`account.ResetPasswordResult`](https://edm115.github.io/miniproto/reference/telegram/types/results/account-reset-password-result.md)
Known selected constructors: [`account.resetPasswordFailedWait`](https://edm115.github.io/miniproto/reference/telegram/types/account/reset-password-failed-wait.md), [`account.resetPasswordOk`](https://edm115.github.io/miniproto/reference/telegram/types/account/reset-password-ok.md), [`account.resetPasswordRequestedWait`](https://edm115.github.io/miniproto/reference/telegram/types/account/reset-password-requested-wait.md)

## Availability evidence

- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
