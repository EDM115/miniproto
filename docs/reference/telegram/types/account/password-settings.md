---
title: "account.passwordSettings"
description: "Telegram type account.passwordSettings returning account.PasswordSettings."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "account.passwordSettings"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "account"
layer: 238
schema_source: "tdlib"
constructor_id: "0x9a5c33e5"
---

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

[`account.PasswordSettings`](/reference/telegram/types/results/account-password-settings/)

## Relationships

- Result family: [`account.PasswordSettings`](/reference/telegram/types/results/account-password-settings/)
- Returned by: [`account.getPasswordSettings()`](/reference/telegram/functions/account/get-password-settings/)

[Schema sources](/reference/telegram/#provenance)
