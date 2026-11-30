---
title: "peerBlocked"
description: "Telegram type peerBlocked returning PeerBlocked."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "peerBlocked"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0xe8fd8014"
---

## Signature

```tl
peerBlocked#e8fd8014 peer_id:Peer date:int = PeerBlocked;
```

## Result type

`PeerBlocked`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| peer_id | Peer | — | — |  |
| date | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import PeerBlocked
```

Public access: `miniproto.raw.types.PeerBlocked`.

## Result family

[`PeerBlocked`](/reference/telegram/types/results/peer-blocked/)

## Relationships

- Result family: [`PeerBlocked`](/reference/telegram/types/results/peer-blocked/)
- Accepted by: [`contacts.blocked`](/reference/telegram/types/contacts/blocked/), [`contacts.blockedSlice`](/reference/telegram/types/contacts/blocked-slice/)

[Schema sources](/reference/telegram/#provenance)
