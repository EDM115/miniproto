---
title: "auth.loginTokenSuccess"
description: "Telegram type auth.loginTokenSuccess returning auth.LoginToken."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "auth.loginTokenSuccess"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "auth"
layer: 238
schema_source: "tdlib"
constructor_id: "0x390d5c5e"
---

## Signature

```tl
auth.loginTokenSuccess#390d5c5e authorization:auth.Authorization = auth.LoginToken;
```

## Result type

`auth.LoginToken`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| authorization | auth.Authorization | — | — |  |

## Python binding

```python
from miniproto.raw.types import AuthLoginTokenSuccess
```

Public access: `miniproto.raw.types.AuthLoginTokenSuccess`.

## Result family

[`auth.LoginToken`](/reference/telegram/types/results/auth-login-token/)

## Relationships

- Result family: [`auth.LoginToken`](/reference/telegram/types/results/auth-login-token/)
- Related constructors: [`auth.loginToken`](/reference/telegram/types/auth/login-token/), [`auth.loginTokenMigrateTo`](/reference/telegram/types/auth/login-token-migrate-to/)
- Returned by: [`auth.exportLoginToken()`](/reference/telegram/functions/auth/export-login-token/), [`auth.importLoginToken()`](/reference/telegram/functions/auth/import-login-token/)

[Schema sources](/reference/telegram/#provenance)
