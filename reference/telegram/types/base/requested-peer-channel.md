# requestedPeerChannel

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/requested-peer-channel/

## Signature

```tl
requestedPeerChannel#8ba403e4 flags:# channel_id:long title:flags.0?string username:flags.1?string photo:flags.2?Photo = RequestedPeer;
```

## Result type

`RequestedPeer`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| channel_id | long | — | — |  |
| title | flags.0?string | flags.0 | — |  |
| username | flags.1?string | flags.1 | — |  |
| photo | flags.2?Photo | flags.2 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| title | 0 | Controlled by `flags`; present when this bit is set. |
| username | 1 | Controlled by `flags`; present when this bit is set. |
| photo | 2 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import RequestedPeerChannel
```

Public access: `miniproto.raw.types.RequestedPeerChannel`.

## Result family

[`RequestedPeer`](https://edm115.github.io/miniproto/reference/telegram/types/results/requested-peer.md)

## Relationships

- Result family: [`RequestedPeer`](https://edm115.github.io/miniproto/reference/telegram/types/results/requested-peer.md)
- Related constructors: [`requestedPeerChat`](https://edm115.github.io/miniproto/reference/telegram/types/base/requested-peer-chat.md), [`requestedPeerUser`](https://edm115.github.io/miniproto/reference/telegram/types/base/requested-peer-user.md)
- Accepted by: [`messageActionRequestedPeerSentMe`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-requested-peer-sent-me.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
