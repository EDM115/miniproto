# account.registerPasskey()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/account/register-passkey/

## Signature

```tl
account.registerPasskey#55b41fd6 credential:InputPasskeyCredential = Passkey;
```

## Result type

`Passkey`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| credential | InputPasskeyCredential | — | — |  |

## Python binding

```python
from miniproto.raw.functions import AccountRegisterPasskey
```

Public access: `miniproto.raw.functions.AccountRegisterPasskey`.

## Result family

[`Passkey`](https://edm115.github.io/miniproto/reference/telegram/types/results/passkey.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`CREDENTIAL_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/credential-invalid.md) | The specified credential is invalid. |
| 400 | [`PASSKEY_ORIGIN_MISMATCH`](https://edm115.github.io/miniproto/reference/telegram/errors/passkey-origin-mismatch.md) | Third-party clients currently don't support passkeys even when changing the origin. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

[`InputPasskeyCredential`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-passkey-credential.md)
Known selected constructors: [`inputPasskeyCredentialPublicKey`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-passkey-credential-public-key.md)

## Returned types

[`Passkey`](https://edm115.github.io/miniproto/reference/telegram/types/results/passkey.md)
Known selected constructors: [`passkey`](https://edm115.github.io/miniproto/reference/telegram/types/base/passkey.md)

## Related methods

[`auth.finishPasskeyLogin()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/finish-passkey-login.md)

## Availability evidence

- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
