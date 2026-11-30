---
title: "inputPasskeyResponseLogin"
description: "Telegram type inputPasskeyResponseLogin returning InputPasskeyResponse."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "inputPasskeyResponseLogin"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0xc31fc14a"
---

## Signature

```tl
inputPasskeyResponseLogin#c31fc14a client_data:DataJSON authenticator_data:bytes signature:bytes user_handle:string = InputPasskeyResponse;
```

## Result type

`InputPasskeyResponse`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| client_data | DataJSON | — | — |  |
| authenticator_data | bytes | — | — |  |
| signature | bytes | — | — |  |
| user_handle | string | — | — |  |

## Python binding

```python
from miniproto.raw.types import InputPasskeyResponseLogin
```

Public access: `miniproto.raw.types.InputPasskeyResponseLogin`.

## Result family

[`InputPasskeyResponse`](/reference/telegram/types/results/input-passkey-response/)

## Relationships

- Result family: [`InputPasskeyResponse`](/reference/telegram/types/results/input-passkey-response/)
- Related constructors: [`inputPasskeyResponseRegister`](/reference/telegram/types/base/input-passkey-response-register/)
- Accepted by: [`inputPasskeyCredentialPublicKey`](/reference/telegram/types/base/input-passkey-credential-public-key/)

[Schema sources](/reference/telegram/#provenance)
