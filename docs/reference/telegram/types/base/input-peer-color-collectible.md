---
title: "inputPeerColorCollectible"
description: "Telegram type inputPeerColorCollectible returning PeerColor."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "inputPeerColorCollectible"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0xb8ea86a9"
---

## Signature

```tl
inputPeerColorCollectible#b8ea86a9 collectible_id:long = PeerColor;
```

## Result type

`PeerColor`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| collectible_id | long | — | — |  |

## Python binding

```python
from miniproto.raw.types import InputPeerColorCollectible
```

Public access: `miniproto.raw.types.InputPeerColorCollectible`.

## Result family

[`PeerColor`](/reference/telegram/types/results/peer-color/)

## Relationships

- Result family: [`PeerColor`](/reference/telegram/types/results/peer-color/)
- Related constructors: [`peerColor`](/reference/telegram/types/base/peer-color/), [`peerColorCollectible`](/reference/telegram/types/base/peer-color-collectible/)
- Accepted by: [`account.updateColor()`](/reference/telegram/functions/account/update-color/), [`channel`](/reference/telegram/types/base/channel/), [`channelAdminLogEventActionChangePeerColor`](/reference/telegram/types/base/channel-admin-log-event-action-change-peer-color/), [`channelAdminLogEventActionChangeProfilePeerColor`](/reference/telegram/types/base/channel-admin-log-event-action-change-profile-peer-color/), [`sponsoredMessage`](/reference/telegram/types/base/sponsored-message/), [`starGiftUnique`](/reference/telegram/types/base/star-gift-unique/), [`user`](/reference/telegram/types/base/user/)

[Schema sources](/reference/telegram/#provenance)
