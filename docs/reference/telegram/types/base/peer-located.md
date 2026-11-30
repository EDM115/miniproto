---
title: "peerLocated"
description: "Telegram type peerLocated returning PeerLocated."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "peerLocated"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0xca461b5d"
---

## Signature

```tl
peerLocated#ca461b5d peer:Peer expires:int distance:int = PeerLocated;
```

## Result type

`PeerLocated`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| peer | Peer | — | — |  |
| expires | int | — | — |  |
| distance | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import PeerLocated
```

Public access: `miniproto.raw.types.PeerLocated`.

## Result family

[`PeerLocated`](/reference/telegram/types/results/peer-located/)

## Relationships

- Result family: [`PeerLocated`](/reference/telegram/types/results/peer-located/)
- Related constructors: [`peerSelfLocated`](/reference/telegram/types/base/peer-self-located/)
- Accepted by: [`updatePeerLocated`](/reference/telegram/types/base/update-peer-located/)

[Schema sources](/reference/telegram/#provenance)
