---
title: "auth.passkeyLoginOptions"
description: "Telegram type auth.passkeyLoginOptions returning auth.PasskeyLoginOptions."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "auth.passkeyLoginOptions"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "auth"
layer: 238
schema_source: "tdlib"
constructor_id: "0xe2037789"
---

## Signature

```tl
auth.passkeyLoginOptions#e2037789 options:DataJSON = auth.PasskeyLoginOptions;
```

## Result type

`auth.PasskeyLoginOptions`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| options | DataJSON | — | — |  |

## Python binding

```python
from miniproto.raw.types import AuthPasskeyLoginOptions
```

Public access: `miniproto.raw.types.AuthPasskeyLoginOptions`.

## Result family

[`auth.PasskeyLoginOptions`](/reference/telegram/types/results/auth-passkey-login-options/)

## Relationships

- Result family: [`auth.PasskeyLoginOptions`](/reference/telegram/types/results/auth-passkey-login-options/)
- Returned by: [`auth.initPasskeyLogin()`](/reference/telegram/functions/auth/init-passkey-login/)

[Schema sources](/reference/telegram/#provenance)
