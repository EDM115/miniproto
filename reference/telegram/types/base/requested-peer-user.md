# requestedPeerUser

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/requested-peer-user/

## Signature

```tl
requestedPeerUser#d62ff46a flags:# user_id:long first_name:flags.0?string last_name:flags.0?string username:flags.1?string photo:flags.2?Photo = RequestedPeer;
```

## Result type

`RequestedPeer`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| user_id | long | — | — |  |
| first_name | flags.0?string | flags.0 | — |  |
| last_name | flags.0?string | flags.0 | — |  |
| username | flags.1?string | flags.1 | — |  |
| photo | flags.2?Photo | flags.2 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| first_name | 0 | Controlled by `flags`; present when this bit is set. |
| last_name | 0 | Controlled by `flags`; present when this bit is set. |
| username | 1 | Controlled by `flags`; present when this bit is set. |
| photo | 2 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import RequestedPeerUser
```

Public access: `miniproto.raw.types.RequestedPeerUser`.

## Result family

[`RequestedPeer`](https://edm115.github.io/miniproto/reference/telegram/types/results/requested-peer.md)

## Relationships

- Result family: [`RequestedPeer`](https://edm115.github.io/miniproto/reference/telegram/types/results/requested-peer.md)
- Related constructors: [`requestedPeerChannel`](https://edm115.github.io/miniproto/reference/telegram/types/base/requested-peer-channel.md), [`requestedPeerChat`](https://edm115.github.io/miniproto/reference/telegram/types/base/requested-peer-chat.md)
- Accepted by: [`messageActionRequestedPeerSentMe`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-requested-peer-sent-me.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
