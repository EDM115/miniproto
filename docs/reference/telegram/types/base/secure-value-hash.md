---
title: "secureValueHash"
description: "Telegram type secureValueHash returning SecureValueHash."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "secureValueHash"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0xed1ecdb0"
---

## Signature

```tl
secureValueHash#ed1ecdb0 type:SecureValueType hash:bytes = SecureValueHash;
```

## Result type

`SecureValueHash`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| type | SecureValueType | — | — |  |
| hash | bytes | — | — |  |

## Python binding

```python
from miniproto.raw.types import SecureValueHash
```

Public access: `miniproto.raw.types.SecureValueHash`.

## Result family

[`SecureValueHash`](/reference/telegram/types/results/secure-value-hash/)

## Relationships

- Result family: [`SecureValueHash`](/reference/telegram/types/results/secure-value-hash/)
- Accepted by: [`account.acceptAuthorization()`](/reference/telegram/functions/account/accept-authorization/)

[Schema sources](/reference/telegram/#provenance)
