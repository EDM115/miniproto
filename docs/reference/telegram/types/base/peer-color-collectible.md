---
title: "peerColorCollectible"
description: "Telegram type peerColorCollectible returning PeerColor."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "peerColorCollectible"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0xb9c0639a"
---

## Signature

```tl
peerColorCollectible#b9c0639a flags:# collectible_id:long gift_emoji_id:long background_emoji_id:long accent_color:int colors:Vector<int> dark_accent_color:flags.0?int dark_colors:flags.1?Vector<int> = PeerColor;
```

## Result type

`PeerColor`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| collectible_id | long | — | — |  |
| gift_emoji_id | long | — | — |  |
| background_emoji_id | long | — | — |  |
| accent_color | int | — | — |  |
| colors | Vector<int> | — | — |  |
| dark_accent_color | flags.0?int | flags.0 | — |  |
| dark_colors | flags.1?Vector<int> | flags.1 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| dark_accent_color | 0 | Controlled by `flags`; present when this bit is set. |
| dark_colors | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import PeerColorCollectible
```

Public access: `miniproto.raw.types.PeerColorCollectible`.

## Result family

[`PeerColor`](/reference/telegram/types/results/peer-color/)

## Relationships

- Result family: [`PeerColor`](/reference/telegram/types/results/peer-color/)
- Related constructors: [`inputPeerColorCollectible`](/reference/telegram/types/base/input-peer-color-collectible/), [`peerColor`](/reference/telegram/types/base/peer-color/)
- Accepted by: [`account.updateColor()`](/reference/telegram/functions/account/update-color/), [`channel`](/reference/telegram/types/base/channel/), [`channelAdminLogEventActionChangePeerColor`](/reference/telegram/types/base/channel-admin-log-event-action-change-peer-color/), [`channelAdminLogEventActionChangeProfilePeerColor`](/reference/telegram/types/base/channel-admin-log-event-action-change-profile-peer-color/), [`sponsoredMessage`](/reference/telegram/types/base/sponsored-message/), [`starGiftUnique`](/reference/telegram/types/base/star-gift-unique/), [`user`](/reference/telegram/types/base/user/)

[Schema sources](/reference/telegram/#provenance)
