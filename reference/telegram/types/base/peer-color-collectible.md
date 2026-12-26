# peerColorCollectible

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/peer-color-collectible/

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

[`PeerColor`](https://edm115.github.io/miniproto/reference/telegram/types/results/peer-color.md)

## Relationships

- Result family: [`PeerColor`](https://edm115.github.io/miniproto/reference/telegram/types/results/peer-color.md)
- Related constructors: [`inputPeerColorCollectible`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-peer-color-collectible.md), [`peerColor`](https://edm115.github.io/miniproto/reference/telegram/types/base/peer-color.md)
- Accepted by: [`account.updateColor()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/update-color.md), [`channel`](https://edm115.github.io/miniproto/reference/telegram/types/base/channel.md), [`channelAdminLogEventActionChangePeerColor`](https://edm115.github.io/miniproto/reference/telegram/types/base/channel-admin-log-event-action-change-peer-color.md), [`channelAdminLogEventActionChangeProfilePeerColor`](https://edm115.github.io/miniproto/reference/telegram/types/base/channel-admin-log-event-action-change-profile-peer-color.md), [`sponsoredMessage`](https://edm115.github.io/miniproto/reference/telegram/types/base/sponsored-message.md), [`starGiftUnique`](https://edm115.github.io/miniproto/reference/telegram/types/base/star-gift-unique.md), [`user`](https://edm115.github.io/miniproto/reference/telegram/types/base/user.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
