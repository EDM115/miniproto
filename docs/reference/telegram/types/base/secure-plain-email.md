---
title: "securePlainEmail"
description: "Telegram type securePlainEmail returning SecurePlainData."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "securePlainEmail"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x21ec5a5f"
---

## Signature

```tl
securePlainEmail#21ec5a5f email:string = SecurePlainData;
```

## Result type

`SecurePlainData`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| email | string | — | — |  |

## Python binding

```python
from miniproto.raw.types import SecurePlainEmail
```

Public access: `miniproto.raw.types.SecurePlainEmail`.

## Result family

[`SecurePlainData`](/reference/telegram/types/results/secure-plain-data/)

## Relationships

- Result family: [`SecurePlainData`](/reference/telegram/types/results/secure-plain-data/)
- Related constructors: [`securePlainPhone`](/reference/telegram/types/base/secure-plain-phone/)
- Accepted by: [`inputSecureValue`](/reference/telegram/types/base/input-secure-value/), [`secureValue`](/reference/telegram/types/base/secure-value/)

[Schema sources](/reference/telegram/#provenance)
