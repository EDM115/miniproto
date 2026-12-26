# account.passwordSettings

Source: https://edm115.github.io/miniproto/reference/telegram/types/account/password-settings/

## Signature

```tl
account.passwordSettings#9a5c33e5 flags:# email:flags.0?string secure_settings:flags.1?SecureSecretSettings = account.PasswordSettings;
```

## Result type

`account.PasswordSettings`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| email | flags.0?string | flags.0 | — |  |
| secure_settings | flags.1?SecureSecretSettings | flags.1 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| email | 0 | Controlled by `flags`; present when this bit is set. |
| secure_settings | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import AccountPasswordSettings
```

Public access: `miniproto.raw.types.AccountPasswordSettings`.

## Result family

[`account.PasswordSettings`](https://edm115.github.io/miniproto/reference/telegram/types/results/account-password-settings.md)

## Relationships

- Result family: [`account.PasswordSettings`](https://edm115.github.io/miniproto/reference/telegram/types/results/account-password-settings.md)
- Returned by: [`account.getPasswordSettings()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/get-password-settings.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
