---
title: "auth.loginToken"
description: "Telegram type auth.loginToken returning auth.LoginToken."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "auth.loginToken"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "auth"
layer: 238
schema_source: "tdlib"
constructor_id: "0x629f1980"
---

## Signature

```tl
auth.loginToken#629f1980 expires:int token:bytes = auth.LoginToken;
```

## Result type

`auth.LoginToken`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| expires | int | — | — |  |
| token | bytes | — | — |  |

## Python binding

```python
from miniproto.raw.types import AuthLoginToken
```

Public access: `miniproto.raw.types.AuthLoginToken`.

## Result family

[`auth.LoginToken`](/reference/telegram/types/results/auth-login-token/)

## Relationships

- Result family: [`auth.LoginToken`](/reference/telegram/types/results/auth-login-token/)
- Related constructors: [`auth.loginTokenMigrateTo`](/reference/telegram/types/auth/login-token-migrate-to/), [`auth.loginTokenSuccess`](/reference/telegram/types/auth/login-token-success/)
- Returned by: [`auth.exportLoginToken()`](/reference/telegram/functions/auth/export-login-token/), [`auth.importLoginToken()`](/reference/telegram/functions/auth/import-login-token/)

[Schema sources](/reference/telegram/#provenance)
