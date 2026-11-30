---
title: "topPeer"
description: "Telegram type topPeer returning TopPeer."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "topPeer"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0xedcdc05b"
---

## Signature

```tl
topPeer#edcdc05b peer:Peer rating:double = TopPeer;
```

## Result type

`TopPeer`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| peer | Peer | — | — |  |
| rating | double | — | — |  |

## Python binding

```python
from miniproto.raw.types import TopPeer
```

Public access: `miniproto.raw.types.TopPeer`.

## Result family

[`TopPeer`](/reference/telegram/types/results/top-peer/)

## Relationships

- Result family: [`TopPeer`](/reference/telegram/types/results/top-peer/)
- Accepted by: [`topPeerCategoryPeers`](/reference/telegram/types/base/top-peer-category-peers/)

[Schema sources](/reference/telegram/#provenance)
