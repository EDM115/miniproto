# account.getAuthorizationForm()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/account/get-authorization-form/

## Signature

```tl
account.getAuthorizationForm#a929597a bot_id:long scope:string public_key:string = account.AuthorizationForm;
```

## Result type

`account.AuthorizationForm`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| bot_id | long | — | — |  |
| scope | string | — | — |  |
| public_key | string | — | — |  |

## Python binding

```python
from miniproto.raw.functions import AccountGetAuthorizationForm
```

Public access: `miniproto.raw.functions.AccountGetAuthorizationForm`.

## Result family

[`account.AuthorizationForm`](https://edm115.github.io/miniproto/reference/telegram/types/results/account-authorization-form.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BOT_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/bot-invalid.md) | This is not a valid bot. |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`PUBLIC_KEY_REQUIRED`](https://edm115.github.io/miniproto/reference/telegram/errors/public-key-required.md) | A public key is required. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`account.AuthorizationForm`](https://edm115.github.io/miniproto/reference/telegram/types/results/account-authorization-form.md)
Known selected constructors: [`account.authorizationForm`](https://edm115.github.io/miniproto/reference/telegram/types/account/authorization-form.md)

## Availability evidence

- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
