---
title: "auth.passwordRecovery"
description: "Telegram type auth.passwordRecovery returning auth.PasswordRecovery."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "auth.passwordRecovery"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "auth"
layer: 238
schema_source: "tdlib"
constructor_id: "0x137948a5"
---

## Signature

```tl
auth.passwordRecovery#137948a5 email_pattern:string = auth.PasswordRecovery;
```

## Result type

`auth.PasswordRecovery`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| email_pattern | string | — | — |  |

## Python binding

```python
from miniproto.raw.types import AuthPasswordRecovery
```

Public access: `miniproto.raw.types.AuthPasswordRecovery`.

## Result family

[`auth.PasswordRecovery`](/reference/telegram/types/results/auth-password-recovery/)

## Relationships

- Result family: [`auth.PasswordRecovery`](/reference/telegram/types/results/auth-password-recovery/)
- Returned by: [`auth.requestPasswordRecovery()`](/reference/telegram/functions/auth/request-password-recovery/)

[Schema sources](/reference/telegram/#provenance)
