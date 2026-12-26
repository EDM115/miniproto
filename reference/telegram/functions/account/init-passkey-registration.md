# account.initPasskeyRegistration()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/account/init-passkey-registration/

## Signature

```tl
account.initPasskeyRegistration#429547e8 = account.PasskeyRegistrationOptions;
```

## Result type

`account.PasskeyRegistrationOptions`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| — | — | — | — | This declaration has no parameters. |

## Python binding

```python
from miniproto.raw.functions import AccountInitPasskeyRegistration
```

Public access: `miniproto.raw.functions.AccountInitPasskeyRegistration`.

## Result family

[`account.PasskeyRegistrationOptions`](https://edm115.github.io/miniproto/reference/telegram/types/results/account-passkey-registration-options.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |
| 403 | [`ACCESS_DENIED`](https://edm115.github.io/miniproto/reference/telegram/errors/access-denied.md) | The account was deactivated, or is a bot/service account. |
| 406 | [`FRESH_RESET_AUTHORISATION_FORBIDDEN`](https://edm115.github.io/miniproto/reference/telegram/errors/fresh-reset-authorisation-forbidden.md) | You can't logout other sessions if less than 24 hours have passed since you logged on the current session. |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`account.PasskeyRegistrationOptions`](https://edm115.github.io/miniproto/reference/telegram/types/results/account-passkey-registration-options.md)
Known selected constructors: [`account.passkeyRegistrationOptions`](https://edm115.github.io/miniproto/reference/telegram/types/account/passkey-registration-options.md)

## Availability evidence

- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
