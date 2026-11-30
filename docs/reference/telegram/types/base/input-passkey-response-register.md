---
title: "inputPasskeyResponseRegister"
description: "Telegram type inputPasskeyResponseRegister returning InputPasskeyResponse."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "inputPasskeyResponseRegister"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x3e63935c"
---

## Signature

```tl
inputPasskeyResponseRegister#3e63935c client_data:DataJSON attestation_data:bytes = InputPasskeyResponse;
```

## Result type

`InputPasskeyResponse`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| client_data | DataJSON | — | — |  |
| attestation_data | bytes | — | — |  |

## Python binding

```python
from miniproto.raw.types import InputPasskeyResponseRegister
```

Public access: `miniproto.raw.types.InputPasskeyResponseRegister`.

## Result family

[`InputPasskeyResponse`](/reference/telegram/types/results/input-passkey-response/)

## Relationships

- Result family: [`InputPasskeyResponse`](/reference/telegram/types/results/input-passkey-response/)
- Related constructors: [`inputPasskeyResponseLogin`](/reference/telegram/types/base/input-passkey-response-login/)
- Accepted by: [`inputPasskeyCredentialPublicKey`](/reference/telegram/types/base/input-passkey-credential-public-key/)

[Schema sources](/reference/telegram/#provenance)
