---
title: "secureData"
description: "Telegram type secureData returning SecureData."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "secureData"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x8aeabec3"
---

## Signature

```tl
secureData#8aeabec3 data:bytes data_hash:bytes secret:bytes = SecureData;
```

## Result type

`SecureData`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| data | bytes | — | — |  |
| data_hash | bytes | — | — |  |
| secret | bytes | — | — |  |

## Python binding

```python
from miniproto.raw.types import SecureData
```

Public access: `miniproto.raw.types.SecureData`.

## Result family

[`SecureData`](/reference/telegram/types/results/secure-data/)

## Relationships

- Result family: [`SecureData`](/reference/telegram/types/results/secure-data/)
- Accepted by: [`inputSecureValue`](/reference/telegram/types/base/input-secure-value/), [`secureValue`](/reference/telegram/types/base/secure-value/)

[Schema sources](/reference/telegram/#provenance)
