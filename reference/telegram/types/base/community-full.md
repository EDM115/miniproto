# communityFull

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/community-full/

## Signature

```tl
communityFull#706702fb flags:# id:long about:string chat_photo:Photo linked_peers:Vector<CommunityPeer> notify_settings:flags.3?PeerNotifySettings admins_count:flags.1?int kicked_count:flags.2?int peer_link_requests_pending:flags.0?int = ChatFull;
```

## Result type

`ChatFull`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| id | long | — | — |  |
| about | string | — | — |  |
| chat_photo | Photo | — | — |  |
| linked_peers | Vector<CommunityPeer> | — | — |  |
| notify_settings | flags.3?PeerNotifySettings | flags.3 | — |  |
| admins_count | flags.1?int | flags.1 | — |  |
| kicked_count | flags.2?int | flags.2 | — |  |
| peer_link_requests_pending | flags.0?int | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| notify_settings | 3 | Controlled by `flags`; present when this bit is set. |
| admins_count | 1 | Controlled by `flags`; present when this bit is set. |
| kicked_count | 2 | Controlled by `flags`; present when this bit is set. |
| peer_link_requests_pending | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import CommunityFull
```

Public access: `miniproto.raw.types.CommunityFull`.

## Result family

[`ChatFull`](https://edm115.github.io/miniproto/reference/telegram/types/results/chat-full.md)

## Relationships

- Result family: [`ChatFull`](https://edm115.github.io/miniproto/reference/telegram/types/results/chat-full.md)
- Related constructors: [`channelFull`](https://edm115.github.io/miniproto/reference/telegram/types/base/channel-full.md), [`chatFull`](https://edm115.github.io/miniproto/reference/telegram/types/base/chat-full.md)
- Accepted by: [`messages.chatFull`](https://edm115.github.io/miniproto/reference/telegram/types/messages/chat-full.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
