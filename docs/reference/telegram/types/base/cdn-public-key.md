---
title: "cdnPublicKey"
description: "Telegram type cdnPublicKey returning CdnPublicKey."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "cdnPublicKey"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0xc982eaba"
---

## Signature

```tl
cdnPublicKey#c982eaba dc_id:int public_key:string = CdnPublicKey;
```

## Result type

`CdnPublicKey`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| dc_id | int | — | — |  |
| public_key | string | — | — |  |

## Python binding

```python
from miniproto.raw.types import CdnPublicKey
```

Public access: `miniproto.raw.types.CdnPublicKey`.

## Result family

[`CdnPublicKey`](/reference/telegram/types/results/cdn-public-key/)

## Relationships

- Result family: [`CdnPublicKey`](/reference/telegram/types/results/cdn-public-key/)
- Accepted by: [`cdnConfig`](/reference/telegram/types/base/cdn-config/)

[Schema sources](/reference/telegram/#provenance)
