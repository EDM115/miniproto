# requestedPeerChat

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/requested-peer-chat/

## Signature

```tl
requestedPeerChat#7307544f flags:# chat_id:long title:flags.0?string photo:flags.2?Photo = RequestedPeer;
```

## Result type

`RequestedPeer`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| chat_id | long | — | — |  |
| title | flags.0?string | flags.0 | — |  |
| photo | flags.2?Photo | flags.2 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| title | 0 | Controlled by `flags`; present when this bit is set. |
| photo | 2 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import RequestedPeerChat
```

Public access: `miniproto.raw.types.RequestedPeerChat`.

## Result family

[`RequestedPeer`](https://edm115.github.io/miniproto/reference/telegram/types/results/requested-peer.md)

## Relationships

- Result family: [`RequestedPeer`](https://edm115.github.io/miniproto/reference/telegram/types/results/requested-peer.md)
- Related constructors: [`requestedPeerChannel`](https://edm115.github.io/miniproto/reference/telegram/types/base/requested-peer-channel.md), [`requestedPeerUser`](https://edm115.github.io/miniproto/reference/telegram/types/base/requested-peer-user.md)
- Accepted by: [`messageActionRequestedPeerSentMe`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-requested-peer-sent-me.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
