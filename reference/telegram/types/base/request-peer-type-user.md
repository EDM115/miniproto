# requestPeerTypeUser

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/request-peer-type-user/

## Signature

```tl
requestPeerTypeUser#5f3b8a00 flags:# bot:flags.0?Bool premium:flags.1?Bool = RequestPeerType;
```

## Result type

`RequestPeerType`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| bot | flags.0?Bool | flags.0 | — |  |
| premium | flags.1?Bool | flags.1 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| bot | 0 | Controlled by `flags`; present when this bit is set. |
| premium | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import RequestPeerTypeUser
```

Public access: `miniproto.raw.types.RequestPeerTypeUser`.

## Result family

[`RequestPeerType`](https://edm115.github.io/miniproto/reference/telegram/types/results/request-peer-type.md)

## Relationships

- Result family: [`RequestPeerType`](https://edm115.github.io/miniproto/reference/telegram/types/results/request-peer-type.md)
- Related constructors: [`requestPeerTypeBroadcast`](https://edm115.github.io/miniproto/reference/telegram/types/base/request-peer-type-broadcast.md), [`requestPeerTypeChat`](https://edm115.github.io/miniproto/reference/telegram/types/base/request-peer-type-chat.md), [`requestPeerTypeCreateBot`](https://edm115.github.io/miniproto/reference/telegram/types/base/request-peer-type-create-bot.md)
- Accepted by: [`buttonTypeRequestPeer`](https://edm115.github.io/miniproto/reference/telegram/types/base/button-type-request-peer.md), [`inputButtonTypeRequestPeer`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-button-type-request-peer.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
