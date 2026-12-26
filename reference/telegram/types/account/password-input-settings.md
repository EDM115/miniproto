# account.passwordInputSettings

Source: https://edm115.github.io/miniproto/reference/telegram/types/account/password-input-settings/

## Signature

```tl
account.passwordInputSettings#c23727c9 flags:# new_algo:flags.0?PasswordKdfAlgo new_password_hash:flags.0?bytes hint:flags.0?string email:flags.1?string new_secure_settings:flags.2?SecureSecretSettings = account.PasswordInputSettings;
```

## Result type

`account.PasswordInputSettings`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| new_algo | flags.0?PasswordKdfAlgo | flags.0 | — |  |
| new_password_hash | flags.0?bytes | flags.0 | — |  |
| hint | flags.0?string | flags.0 | — |  |
| email | flags.1?string | flags.1 | — |  |
| new_secure_settings | flags.2?SecureSecretSettings | flags.2 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| new_algo | 0 | Controlled by `flags`; present when this bit is set. |
| new_password_hash | 0 | Controlled by `flags`; present when this bit is set. |
| hint | 0 | Controlled by `flags`; present when this bit is set. |
| email | 1 | Controlled by `flags`; present when this bit is set. |
| new_secure_settings | 2 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import AccountPasswordInputSettings
```

Public access: `miniproto.raw.types.AccountPasswordInputSettings`.

## Result family

[`account.PasswordInputSettings`](https://edm115.github.io/miniproto/reference/telegram/types/results/account-password-input-settings.md)

## Relationships

- Result family: [`account.PasswordInputSettings`](https://edm115.github.io/miniproto/reference/telegram/types/results/account-password-input-settings.md)
- Accepted by: [`account.updatePasswordSettings()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/update-password-settings.md), [`auth.recoverPassword()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/recover-password.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
