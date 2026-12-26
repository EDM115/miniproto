# auth.firebasePnvSignUp()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/auth/firebase-pnv-sign-up/

## Signature

```tl
auth.firebasePnvSignUp#783f6b56 flags:# no_joined_notifications:flags.0?true first_name:string last_name:string = auth.Authorization;
```

## Result type

`auth.Authorization`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| no_joined_notifications | flags.0?true | flags.0 | — |  |
| first_name | string | — | — |  |
| last_name | string | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| no_joined_notifications | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.functions import AuthFirebasePnvSignUp
```

Public access: `miniproto.raw.functions.AuthFirebasePnvSignUp`.

## Result family

[`auth.Authorization`](https://edm115.github.io/miniproto/reference/telegram/types/results/auth-authorization.md)

## RPC errors

No RPC errors are mapped to this method by the pinned error database.

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`auth.Authorization`](https://edm115.github.io/miniproto/reference/telegram/types/results/auth-authorization.md)
Known selected constructors: [`auth.authorization`](https://edm115.github.io/miniproto/reference/telegram/types/auth/authorization.md), [`auth.authorizationSignUpRequired`](https://edm115.github.io/miniproto/reference/telegram/types/auth/authorization-sign-up-required.md)

## Related methods

[`auth.checkPassword()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/check-password.md), [`auth.finishFirebasePnvLogin()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/finish-firebase-pnv-login.md), [`auth.finishPasskeyLogin()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/finish-passkey-login.md), [`auth.importAuthorization()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/import-authorization.md), [`auth.importBotAuthorization()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/import-bot-authorization.md), [`auth.importWebTokenAuthorization()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/import-web-token-authorization.md), [`auth.recoverPassword()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/recover-password.md), [`auth.signIn()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/sign-in.md), [`auth.signUp()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/sign-up.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
