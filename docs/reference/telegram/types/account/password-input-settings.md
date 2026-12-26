---
title: "account.passwordInputSettings"
description: "Telegram type account.passwordInputSettings returning account.PasswordInputSettings."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "account.passwordInputSettings"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "account"
layer: 238
schema_source: "tdlib"
constructor_id: "0xc23727c9"
---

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

[`account.PasswordInputSettings`](/reference/telegram/types/results/account-password-input-settings/)

## Relationships

- Result family: [`account.PasswordInputSettings`](/reference/telegram/types/results/account-password-input-settings/)
- Accepted by: [`account.updatePasswordSettings()`](/reference/telegram/functions/account/update-password-settings/), [`auth.recoverPassword()`](/reference/telegram/functions/auth/recover-password/)

[Schema sources](/reference/telegram/#provenance)
