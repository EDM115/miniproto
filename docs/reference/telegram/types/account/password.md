---
title: "account.password"
description: "Telegram type account.password returning account.Password."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "account.password"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "account"
layer: 238
schema_source: "tdlib"
constructor_id: "0x957b50fb"
---

## Signature

```tl
account.password#957b50fb flags:# has_recovery:flags.0?true has_secure_values:flags.1?true has_password:flags.2?true current_algo:flags.2?PasswordKdfAlgo srp_B:flags.2?bytes srp_id:flags.2?long hint:flags.3?string email_unconfirmed_pattern:flags.4?string new_algo:PasswordKdfAlgo new_secure_algo:SecurePasswordKdfAlgo secure_random:bytes pending_reset_date:flags.5?int login_email_pattern:flags.6?string = account.Password;
```

## Result type

`account.Password`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| has_recovery | flags.0?true | flags.0 | — |  |
| has_secure_values | flags.1?true | flags.1 | — |  |
| has_password | flags.2?true | flags.2 | — |  |
| current_algo | flags.2?PasswordKdfAlgo | flags.2 | — |  |
| srp_B | flags.2?bytes | flags.2 | — |  |
| srp_id | flags.2?long | flags.2 | — |  |
| hint | flags.3?string | flags.3 | — |  |
| email_unconfirmed_pattern | flags.4?string | flags.4 | — |  |
| new_algo | PasswordKdfAlgo | — | — |  |
| new_secure_algo | SecurePasswordKdfAlgo | — | — |  |
| secure_random | bytes | — | — |  |
| pending_reset_date | flags.5?int | flags.5 | — |  |
| login_email_pattern | flags.6?string | flags.6 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| has_recovery | 0 | Controlled by `flags`; present when this bit is set. |
| has_secure_values | 1 | Controlled by `flags`; present when this bit is set. |
| has_password | 2 | Controlled by `flags`; present when this bit is set. |
| current_algo | 2 | Controlled by `flags`; present when this bit is set. |
| srp_B | 2 | Controlled by `flags`; present when this bit is set. |
| srp_id | 2 | Controlled by `flags`; present when this bit is set. |
| hint | 3 | Controlled by `flags`; present when this bit is set. |
| email_unconfirmed_pattern | 4 | Controlled by `flags`; present when this bit is set. |
| pending_reset_date | 5 | Controlled by `flags`; present when this bit is set. |
| login_email_pattern | 6 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import AccountPassword
```

Public access: `miniproto.raw.types.AccountPassword`.

## Result family

[`account.Password`](/reference/telegram/types/results/account-password/)

## Relationships

- Result family: [`account.Password`](/reference/telegram/types/results/account-password/)
- Returned by: [`account.getPassword()`](/reference/telegram/functions/account/get-password/)

[Schema sources](/reference/telegram/#provenance)
