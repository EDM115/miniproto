---
title: "topPeerCategoryPeers"
description: "Telegram type topPeerCategoryPeers returning TopPeerCategoryPeers."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "topPeerCategoryPeers"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0xfb834291"
---

## Signature

```tl
topPeerCategoryPeers#fb834291 category:TopPeerCategory count:int peers:Vector<TopPeer> = TopPeerCategoryPeers;
```

## Result type

`TopPeerCategoryPeers`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| category | TopPeerCategory | — | — |  |
| count | int | — | — |  |
| peers | Vector<TopPeer> | — | — |  |

## Python binding

```python
from miniproto.raw.types import TopPeerCategoryPeers
```

Public access: `miniproto.raw.types.TopPeerCategoryPeers`.

## Result family

[`TopPeerCategoryPeers`](/reference/telegram/types/results/top-peer-category-peers/)

## Relationships

- Result family: [`TopPeerCategoryPeers`](/reference/telegram/types/results/top-peer-category-peers/)
- Accepted by: [`contacts.topPeers`](/reference/telegram/types/contacts/top-peers/)

[Schema sources](/reference/telegram/#provenance)
