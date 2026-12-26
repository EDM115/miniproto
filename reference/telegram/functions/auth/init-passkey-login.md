# auth.initPasskeyLogin()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/auth/init-passkey-login/

## Signature

```tl
auth.initPasskeyLogin#518ad0b7 api_id:int api_hash:string = auth.PasskeyLoginOptions;
```

## Result type

`auth.PasskeyLoginOptions`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| api_id | int | — | — |  |
| api_hash | string | — | — |  |

## Python binding

```python
from miniproto.raw.functions import AuthInitPasskeyLogin
```

Public access: `miniproto.raw.functions.AuthInitPasskeyLogin`.

## Result family

[`auth.PasskeyLoginOptions`](https://edm115.github.io/miniproto/reference/telegram/types/results/auth-passkey-login-options.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`API_ID_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/api-id-invalid.md) | API ID invalid. |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 500 | [`AUTH_RESTART`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-restart.md) | Restart the authorization process. |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`auth.PasskeyLoginOptions`](https://edm115.github.io/miniproto/reference/telegram/types/results/auth-passkey-login-options.md)
Known selected constructors: [`auth.passkeyLoginOptions`](https://edm115.github.io/miniproto/reference/telegram/types/auth/passkey-login-options.md)

## Availability evidence

- unauthenticated allowed
- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
