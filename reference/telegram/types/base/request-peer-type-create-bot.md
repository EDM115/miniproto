# requestPeerTypeCreateBot

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/request-peer-type-create-bot/

## Signature

```tl
requestPeerTypeCreateBot#3e81e078 flags:# bot_managed:flags.0?true suggested_name:flags.1?string suggested_username:flags.2?string = RequestPeerType;
```

## Result type

`RequestPeerType`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| bot_managed | flags.0?true | flags.0 | — |  |
| suggested_name | flags.1?string | flags.1 | — |  |
| suggested_username | flags.2?string | flags.2 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| bot_managed | 0 | Controlled by `flags`; present when this bit is set. |
| suggested_name | 1 | Controlled by `flags`; present when this bit is set. |
| suggested_username | 2 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import RequestPeerTypeCreateBot
```

Public access: `miniproto.raw.types.RequestPeerTypeCreateBot`.

## Result family

[`RequestPeerType`](https://edm115.github.io/miniproto/reference/telegram/types/results/request-peer-type.md)

## Relationships

- Result family: [`RequestPeerType`](https://edm115.github.io/miniproto/reference/telegram/types/results/request-peer-type.md)
- Related constructors: [`requestPeerTypeBroadcast`](https://edm115.github.io/miniproto/reference/telegram/types/base/request-peer-type-broadcast.md), [`requestPeerTypeChat`](https://edm115.github.io/miniproto/reference/telegram/types/base/request-peer-type-chat.md), [`requestPeerTypeUser`](https://edm115.github.io/miniproto/reference/telegram/types/base/request-peer-type-user.md)
- Accepted by: [`buttonTypeRequestPeer`](https://edm115.github.io/miniproto/reference/telegram/types/base/button-type-request-peer.md), [`inputButtonTypeRequestPeer`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-button-type-request-peer.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
