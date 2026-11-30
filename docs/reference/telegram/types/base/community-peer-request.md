---
title: "communityPeerRequest"
description: "Telegram type communityPeerRequest returning CommunityPeerRequest."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "communityPeerRequest"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x7beafa85"
---

## Signature

```tl
communityPeerRequest#7beafa85 flags:# visible:flags.0?true peer:Peer requested_by:long date:int = CommunityPeerRequest;
```

## Result type

`CommunityPeerRequest`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| visible | flags.0?true | flags.0 | — |  |
| peer | Peer | — | — |  |
| requested_by | long | — | — |  |
| date | int | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| visible | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import CommunityPeerRequest
```

Public access: `miniproto.raw.types.CommunityPeerRequest`.

## Result family

[`CommunityPeerRequest`](/reference/telegram/types/results/community-peer-request/)

## Relationships

- Result family: [`CommunityPeerRequest`](/reference/telegram/types/results/community-peer-request/)
- Accepted by: [`communities.peerLinkRequests`](/reference/telegram/types/communities/peer-link-requests/)

[Schema sources](/reference/telegram/#provenance)
