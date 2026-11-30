---
title: "securePlainPhone"
description: "Telegram type securePlainPhone returning SecurePlainData."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "securePlainPhone"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x7d6099dd"
---

## Signature

```tl
securePlainPhone#7d6099dd phone:string = SecurePlainData;
```

## Result type

`SecurePlainData`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| phone | string | — | — |  |

## Python binding

```python
from miniproto.raw.types import SecurePlainPhone
```

Public access: `miniproto.raw.types.SecurePlainPhone`.

## Result family

[`SecurePlainData`](/reference/telegram/types/results/secure-plain-data/)

## Relationships

- Result family: [`SecurePlainData`](/reference/telegram/types/results/secure-plain-data/)
- Related constructors: [`securePlainEmail`](/reference/telegram/types/base/secure-plain-email/)
- Accepted by: [`inputSecureValue`](/reference/telegram/types/base/input-secure-value/), [`secureValue`](/reference/telegram/types/base/secure-value/)

[Schema sources](/reference/telegram/#provenance)
