---
title: "tonConnectManifest"
description: "Telegram type tonConnectManifest returning TonConnectManifest."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "tonConnectManifest"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x12229264"
---

## Signature

```tl
tonConnectManifest#12229264 flags:# url:string name:string icon:flags.0?WebDocument = TonConnectManifest;
```

## Result type

`TonConnectManifest`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| url | string | — | — |  |
| name | string | — | — |  |
| icon | flags.0?WebDocument | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| icon | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import TonConnectManifest
```

Public access: `miniproto.raw.types.TonConnectManifest`.

## Result family

[`TonConnectManifest`](/reference/telegram/types/results/ton-connect-manifest/)

## Relationships

- Result family: [`TonConnectManifest`](/reference/telegram/types/results/ton-connect-manifest/)
- Accepted by: [`tonConnectSession`](/reference/telegram/types/base/ton-connect-session/)

[Schema sources](/reference/telegram/#provenance)
