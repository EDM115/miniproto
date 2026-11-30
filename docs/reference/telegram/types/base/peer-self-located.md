---
title: "peerSelfLocated"
description: "Telegram type peerSelfLocated returning PeerLocated."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "peerSelfLocated"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0xf8ec284b"
---

## Signature

```tl
peerSelfLocated#f8ec284b expires:int = PeerLocated;
```

## Result type

`PeerLocated`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| expires | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import PeerSelfLocated
```

Public access: `miniproto.raw.types.PeerSelfLocated`.

## Result family

[`PeerLocated`](/reference/telegram/types/results/peer-located/)

## Relationships

- Result family: [`PeerLocated`](/reference/telegram/types/results/peer-located/)
- Related constructors: [`peerLocated`](/reference/telegram/types/base/peer-located/)
- Accepted by: [`updatePeerLocated`](/reference/telegram/types/base/update-peer-located/)

[Schema sources](/reference/telegram/#provenance)
