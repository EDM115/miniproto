# auth.acceptLoginToken()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/auth/accept-login-token/

## Signature

```tl
auth.acceptLoginToken#e894ad4d token:bytes = Authorization;
```

## Result type

`Authorization`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| token | bytes | — | — |  |

## Python binding

```python
from miniproto.raw.functions import AuthAcceptLoginToken
```

Public access: `miniproto.raw.functions.AuthAcceptLoginToken`.

## Result family

[`Authorization`](https://edm115.github.io/miniproto/reference/telegram/types/results/authorization.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`AUTH_TOKEN_ALREADY_ACCEPTED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-token-already-accepted.md) | The specified auth token was already accepted. |
| 400 | [`AUTH_TOKEN_EXCEPTION`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-token-exception.md) | An error occurred while importing the auth token. |
| 400 | [`AUTH_TOKEN_EXPIRED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-token-expired.md) | The authorization token has expired. |
| 400 | [`AUTH_TOKEN_INVALIDX`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-token-invalidx.md) | The specified auth token is invalid. |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`Authorization`](https://edm115.github.io/miniproto/reference/telegram/types/results/authorization.md)
Known selected constructors: [`authorization`](https://edm115.github.io/miniproto/reference/telegram/types/base/authorization.md)

## Availability evidence

- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
