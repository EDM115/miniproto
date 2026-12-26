---
title: "inputPasskeyCredentialPublicKey"
description: "Telegram type inputPasskeyCredentialPublicKey returning InputPasskeyCredential."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "inputPasskeyCredentialPublicKey"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x3c27b78f"
---

## Signature

```tl
inputPasskeyCredentialPublicKey#3c27b78f id:string raw_id:string response:InputPasskeyResponse = InputPasskeyCredential;
```

## Result type

`InputPasskeyCredential`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| id | string | — | — |  |
| raw_id | string | — | — |  |
| response | InputPasskeyResponse | — | — |  |

## Python binding

```python
from miniproto.raw.types import InputPasskeyCredentialPublicKey
```

Public access: `miniproto.raw.types.InputPasskeyCredentialPublicKey`.

## Result family

[`InputPasskeyCredential`](/reference/telegram/types/results/input-passkey-credential/)

## Relationships

- Result family: [`InputPasskeyCredential`](/reference/telegram/types/results/input-passkey-credential/)
- Accepted by: [`account.registerPasskey()`](/reference/telegram/functions/account/register-passkey/), [`auth.finishPasskeyLogin()`](/reference/telegram/functions/auth/finish-passkey-login/)

[Schema sources](/reference/telegram/#provenance)
