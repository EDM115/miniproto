---
title: "auth.firebasePnvIntent"
description: "Telegram type auth.firebasePnvIntent returning auth.FirebasePnvIntent."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "auth.firebasePnvIntent"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "auth"
layer: 238
schema_source: "tdlib"
constructor_id: "0xdf5ac00c"
---

## Signature

```tl
auth.firebasePnvIntent#df5ac00c nonce:string digital_credential_payload:string = auth.FirebasePnvIntent;
```

## Result type

`auth.FirebasePnvIntent`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| nonce | string | — | — |  |
| digital_credential_payload | string | — | — |  |

## Python binding

```python
from miniproto.raw.types import AuthFirebasePnvIntent
```

Public access: `miniproto.raw.types.AuthFirebasePnvIntent`.

## Result family

[`auth.FirebasePnvIntent`](/reference/telegram/types/results/auth-firebase-pnv-intent/)

## Relationships

- Result family: [`auth.FirebasePnvIntent`](/reference/telegram/types/results/auth-firebase-pnv-intent/)
- Returned by: [`auth.initFirebasePnvLogin()`](/reference/telegram/functions/auth/init-firebase-pnv-login/)

[Schema sources](/reference/telegram/#provenance)
