# peerColor

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/peer-color/

## Signature

```tl
peerColor#b54b5acf flags:# color:flags.0?int background_emoji_id:flags.1?long = PeerColor;
```

## Result type

`PeerColor`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| color | flags.0?int | flags.0 | — |  |
| background_emoji_id | flags.1?long | flags.1 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| color | 0 | Controlled by `flags`; present when this bit is set. |
| background_emoji_id | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import PeerColor
```

Public access: `miniproto.raw.types.PeerColor`.

## Result family

[`PeerColor`](https://edm115.github.io/miniproto/reference/telegram/types/results/peer-color.md)

## Relationships

- Result family: [`PeerColor`](https://edm115.github.io/miniproto/reference/telegram/types/results/peer-color.md)
- Related constructors: [`inputPeerColorCollectible`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-peer-color-collectible.md), [`peerColorCollectible`](https://edm115.github.io/miniproto/reference/telegram/types/base/peer-color-collectible.md)
- Accepted by: [`account.updateColor()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/update-color.md), [`channel`](https://edm115.github.io/miniproto/reference/telegram/types/base/channel.md), [`channelAdminLogEventActionChangePeerColor`](https://edm115.github.io/miniproto/reference/telegram/types/base/channel-admin-log-event-action-change-peer-color.md), [`channelAdminLogEventActionChangeProfilePeerColor`](https://edm115.github.io/miniproto/reference/telegram/types/base/channel-admin-log-event-action-change-profile-peer-color.md), [`sponsoredMessage`](https://edm115.github.io/miniproto/reference/telegram/types/base/sponsored-message.md), [`starGiftUnique`](https://edm115.github.io/miniproto/reference/telegram/types/base/star-gift-unique.md), [`user`](https://edm115.github.io/miniproto/reference/telegram/types/base/user.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
