# auth.exportLoginToken()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/auth/export-login-token/

## Signature

```tl
auth.exportLoginToken#b7e085fe api_id:int api_hash:string except_ids:Vector<long> = auth.LoginToken;
```

## Result type

`auth.LoginToken`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| api_id | int | — | — |  |
| api_hash | string | — | — |  |
| except_ids | Vector<long> | — | — |  |

## Python binding

```python
from miniproto.raw.functions import AuthExportLoginToken
```

Public access: `miniproto.raw.functions.AuthExportLoginToken`.

## Result family

[`auth.LoginToken`](https://edm115.github.io/miniproto/reference/telegram/types/results/auth-login-token.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`API_ID_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/api-id-invalid.md) | API ID invalid. |
| 400 | [`API_ID_PUBLISHED_FLOOD`](https://edm115.github.io/miniproto/reference/telegram/errors/api-id-published-flood.md) | This API id was published somewhere, you can't use it now. |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 500 | [`AUTH_RESTART`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-restart.md) | Restart the authorization process. |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`auth.LoginToken`](https://edm115.github.io/miniproto/reference/telegram/types/results/auth-login-token.md)
Known selected constructors: [`auth.loginToken`](https://edm115.github.io/miniproto/reference/telegram/types/auth/login-token.md), [`auth.loginTokenMigrateTo`](https://edm115.github.io/miniproto/reference/telegram/types/auth/login-token-migrate-to.md), [`auth.loginTokenSuccess`](https://edm115.github.io/miniproto/reference/telegram/types/auth/login-token-success.md)

## Related methods

[`auth.importLoginToken()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/import-login-token.md)

## Availability evidence

- unauthenticated allowed
- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
