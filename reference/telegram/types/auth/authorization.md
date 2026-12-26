# auth.authorization

Source: https://edm115.github.io/miniproto/reference/telegram/types/auth/authorization/

## Signature

```tl
auth.authorization#2ea2c0d4 flags:# setup_password_required:flags.1?true otherwise_relogin_days:flags.1?int tmp_sessions:flags.0?int future_auth_token:flags.2?bytes user:User = auth.Authorization;
```

## Result type

`auth.Authorization`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| setup_password_required | flags.1?true | flags.1 | — |  |
| otherwise_relogin_days | flags.1?int | flags.1 | — |  |
| tmp_sessions | flags.0?int | flags.0 | — |  |
| future_auth_token | flags.2?bytes | flags.2 | — |  |
| user | User | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| setup_password_required | 1 | Controlled by `flags`; present when this bit is set. |
| otherwise_relogin_days | 1 | Controlled by `flags`; present when this bit is set. |
| tmp_sessions | 0 | Controlled by `flags`; present when this bit is set. |
| future_auth_token | 2 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import AuthAuthorization
```

Public access: `miniproto.raw.types.AuthAuthorization`.

## Result family

[`auth.Authorization`](https://edm115.github.io/miniproto/reference/telegram/types/results/auth-authorization.md)

## Relationships

- Result family: [`auth.Authorization`](https://edm115.github.io/miniproto/reference/telegram/types/results/auth-authorization.md)
- Related constructors: [`auth.authorizationSignUpRequired`](https://edm115.github.io/miniproto/reference/telegram/types/auth/authorization-sign-up-required.md)
- Accepted by: [`auth.loginTokenSuccess`](https://edm115.github.io/miniproto/reference/telegram/types/auth/login-token-success.md), [`auth.sentCodeSuccess`](https://edm115.github.io/miniproto/reference/telegram/types/auth/sent-code-success.md)
- Returned by: [`auth.checkPassword()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/check-password.md), [`auth.finishFirebasePnvLogin()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/finish-firebase-pnv-login.md), [`auth.finishPasskeyLogin()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/finish-passkey-login.md), [`auth.firebasePnvSignUp()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/firebase-pnv-sign-up.md), [`auth.importAuthorization()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/import-authorization.md), [`auth.importBotAuthorization()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/import-bot-authorization.md), [`auth.importWebTokenAuthorization()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/import-web-token-authorization.md), [`auth.recoverPassword()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/recover-password.md), [`auth.signIn()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/sign-in.md), [`auth.signUp()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/sign-up.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
