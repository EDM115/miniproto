---
title: "sponsoredPeer"
description: "Telegram type sponsoredPeer returning SponsoredPeer."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "sponsoredPeer"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0xc69708d3"
---

## Signature

```tl
sponsoredPeer#c69708d3 flags:# random_id:bytes peer:Peer sponsor_info:flags.0?string additional_info:flags.1?string = SponsoredPeer;
```

## Result type

`SponsoredPeer`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| random_id | bytes | — | — |  |
| peer | Peer | — | — |  |
| sponsor_info | flags.0?string | flags.0 | — |  |
| additional_info | flags.1?string | flags.1 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| sponsor_info | 0 | Controlled by `flags`; present when this bit is set. |
| additional_info | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import SponsoredPeer
```

Public access: `miniproto.raw.types.SponsoredPeer`.

## Result family

[`SponsoredPeer`](/reference/telegram/types/results/sponsored-peer/)

## Relationships

- Result family: [`SponsoredPeer`](/reference/telegram/types/results/sponsored-peer/)
- Accepted by: [`contacts.sponsoredPeers`](/reference/telegram/types/contacts/sponsored-peers/)

[Schema sources](/reference/telegram/#provenance)
