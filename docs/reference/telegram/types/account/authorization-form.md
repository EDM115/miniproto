---
title: "account.authorizationForm"
description: "Telegram type account.authorizationForm returning account.AuthorizationForm."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "account.authorizationForm"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "account"
layer: 238
schema_source: "tdlib"
constructor_id: "0xad2e1cd8"
---

## Signature

```tl
account.authorizationForm#ad2e1cd8 flags:# required_types:Vector<SecureRequiredType> values:Vector<SecureValue> errors:Vector<SecureValueError> users:Vector<User> privacy_policy_url:flags.0?string = account.AuthorizationForm;
```

## Result type

`account.AuthorizationForm`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| required_types | Vector<SecureRequiredType> | — | — |  |
| values | Vector<SecureValue> | — | — |  |
| errors | Vector<SecureValueError> | — | — |  |
| users | Vector<User> | — | — |  |
| privacy_policy_url | flags.0?string | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| privacy_policy_url | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import AccountAuthorizationForm
```

Public access: `miniproto.raw.types.AccountAuthorizationForm`.

## Result family

[`account.AuthorizationForm`](/reference/telegram/types/results/account-authorization-form/)

## Relationships

- Result family: [`account.AuthorizationForm`](/reference/telegram/types/results/account-authorization-form/)
- Returned by: [`account.getAuthorizationForm()`](/reference/telegram/functions/account/get-authorization-form/)

[Schema sources](/reference/telegram/#provenance)
