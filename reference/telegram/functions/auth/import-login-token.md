# auth.importLoginToken()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/auth/import-login-token/

## Signature

```tl
auth.importLoginToken#95ac5ce4 token:bytes = auth.LoginToken;
```

## Result type

`auth.LoginToken`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| token | bytes | — | — |  |

## Python binding

```python
from miniproto.raw.functions import AuthImportLoginToken
```

Public access: `miniproto.raw.functions.AuthImportLoginToken`.

## Result family

[`auth.LoginToken`](https://edm115.github.io/miniproto/reference/telegram/types/results/auth-login-token.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`AUTH_TOKEN_ALREADY_ACCEPTED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-token-already-accepted.md) | The specified auth token was already accepted. |
| 400 | [`AUTH_TOKEN_EXPIRED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-token-expired.md) | The authorization token has expired. |
| 400 | [`AUTH_TOKEN_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-token-invalid.md) | The specified auth token is invalid. |
| 400 | [`AUTH_TOKEN_INVALIDX`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-token-invalidx.md) | The specified auth token is invalid. |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`auth.LoginToken`](https://edm115.github.io/miniproto/reference/telegram/types/results/auth-login-token.md)
Known selected constructors: [`auth.loginToken`](https://edm115.github.io/miniproto/reference/telegram/types/auth/login-token.md), [`auth.loginTokenMigrateTo`](https://edm115.github.io/miniproto/reference/telegram/types/auth/login-token-migrate-to.md), [`auth.loginTokenSuccess`](https://edm115.github.io/miniproto/reference/telegram/types/auth/login-token-success.md)

## Related methods

[`auth.exportLoginToken()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/export-login-token.md)

## Availability evidence

- unauthenticated allowed
- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
