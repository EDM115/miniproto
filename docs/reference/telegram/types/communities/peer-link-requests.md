---
title: "communities.peerLinkRequests"
description: "Telegram type communities.peerLinkRequests returning communities.PeerLinkRequests."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "communities.peerLinkRequests"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "communities"
layer: 238
schema_source: "tdlib"
constructor_id: "0x2244afad"
---

## Signature

```tl
communities.peerLinkRequests#2244afad flags:# total_count:int requests:Vector<CommunityPeerRequest> next_offset:flags.0?string chats:Vector<Chat> users:Vector<User> = communities.PeerLinkRequests;
```

## Result type

`communities.PeerLinkRequests`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| total_count | int | — | — |  |
| requests | Vector<CommunityPeerRequest> | — | — |  |
| next_offset | flags.0?string | flags.0 | — |  |
| chats | Vector<Chat> | — | — |  |
| users | Vector<User> | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| next_offset | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import CommunitiesPeerLinkRequests
```

Public access: `miniproto.raw.types.CommunitiesPeerLinkRequests`.

## Result family

[`communities.PeerLinkRequests`](/reference/telegram/types/results/communities-peer-link-requests/)

## Relationships

- Result family: [`communities.PeerLinkRequests`](/reference/telegram/types/results/communities-peer-link-requests/)
- Returned by: [`communities.getPeerLinkRequests()`](/reference/telegram/functions/communities/get-peer-link-requests/)

[Schema sources](/reference/telegram/#provenance)
