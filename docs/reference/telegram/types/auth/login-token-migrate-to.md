---
title: "auth.loginTokenMigrateTo"
description: "Telegram type auth.loginTokenMigrateTo returning auth.LoginToken."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "auth.loginTokenMigrateTo"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "auth"
layer: 238
schema_source: "tdlib"
constructor_id: "0x068e9916"
---

## Signature

```tl
auth.loginTokenMigrateTo#068e9916 dc_id:int token:bytes = auth.LoginToken;
```

## Result type

`auth.LoginToken`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| dc_id | int | — | — |  |
| token | bytes | — | — |  |

## Python binding

```python
from miniproto.raw.types import AuthLoginTokenMigrateTo
```

Public access: `miniproto.raw.types.AuthLoginTokenMigrateTo`.

## Result family

[`auth.LoginToken`](/reference/telegram/types/results/auth-login-token/)

## Relationships

- Result family: [`auth.LoginToken`](/reference/telegram/types/results/auth-login-token/)
- Related constructors: [`auth.loginToken`](/reference/telegram/types/auth/login-token/), [`auth.loginTokenSuccess`](/reference/telegram/types/auth/login-token-success/)
- Returned by: [`auth.exportLoginToken()`](/reference/telegram/functions/auth/export-login-token/), [`auth.importLoginToken()`](/reference/telegram/functions/auth/import-login-token/)

[Schema sources](/reference/telegram/#provenance)
