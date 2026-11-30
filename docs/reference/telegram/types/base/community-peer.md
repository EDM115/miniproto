---
title: "communityPeer"
description: "Telegram type communityPeer returning CommunityPeer."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "communityPeer"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x76141ebd"
---

## Signature

```tl
communityPeer#76141ebd flags:# can_view_history:flags.2?true visible:flags.0?Bool peer:Peer = CommunityPeer;
```

## Result type

`CommunityPeer`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| can_view_history | flags.2?true | flags.2 | — |  |
| visible | flags.0?Bool | flags.0 | — |  |
| peer | Peer | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| can_view_history | 2 | Controlled by `flags`; present when this bit is set. |
| visible | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import CommunityPeer
```

Public access: `miniproto.raw.types.CommunityPeer`.

## Result family

[`CommunityPeer`](/reference/telegram/types/results/community-peer/)

## Relationships

- Result family: [`CommunityPeer`](/reference/telegram/types/results/community-peer/)
- Accepted by: [`communityFull`](/reference/telegram/types/base/community-full/)

[Schema sources](/reference/telegram/#provenance)
