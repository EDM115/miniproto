# inputPeerColorCollectible

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/input-peer-color-collectible/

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

[`PeerColor`](https://edm115.github.io/miniproto/reference/telegram/types/results/peer-color.md)

## Relationships

- Result family: [`PeerColor`](https://edm115.github.io/miniproto/reference/telegram/types/results/peer-color.md)
- Related constructors: [`peerColor`](https://edm115.github.io/miniproto/reference/telegram/types/base/peer-color.md), [`peerColorCollectible`](https://edm115.github.io/miniproto/reference/telegram/types/base/peer-color-collectible.md)
- Accepted by: [`account.updateColor()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/update-color.md), [`channel`](https://edm115.github.io/miniproto/reference/telegram/types/base/channel.md), [`channelAdminLogEventActionChangePeerColor`](https://edm115.github.io/miniproto/reference/telegram/types/base/channel-admin-log-event-action-change-peer-color.md), [`channelAdminLogEventActionChangeProfilePeerColor`](https://edm115.github.io/miniproto/reference/telegram/types/base/channel-admin-log-event-action-change-profile-peer-color.md), [`sponsoredMessage`](https://edm115.github.io/miniproto/reference/telegram/types/base/sponsored-message.md), [`starGiftUnique`](https://edm115.github.io/miniproto/reference/telegram/types/base/star-gift-unique.md), [`user`](https://edm115.github.io/miniproto/reference/telegram/types/base/user.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
