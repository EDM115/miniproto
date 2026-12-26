---
title: "cdnConfig"
description: "Telegram type cdnConfig returning CdnConfig."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "cdnConfig"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x5725e40a"
---

## Signature

```tl
cdnConfig#5725e40a public_keys:Vector<CdnPublicKey> = CdnConfig;
```

## Result type

`CdnConfig`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| public_keys | Vector<CdnPublicKey> | — | — |  |

## Python binding

```python
from miniproto.raw.types import CdnConfig
```

Public access: `miniproto.raw.types.CdnConfig`.

## Result family

[`CdnConfig`](/reference/telegram/types/results/cdn-config/)

## Relationships

- Result family: [`CdnConfig`](/reference/telegram/types/results/cdn-config/)
- Returned by: [`help.getCdnConfig()`](/reference/telegram/functions/help/get-cdn-config/)

[Schema sources](/reference/telegram/#provenance)
