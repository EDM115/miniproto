# notifyPeer

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/notify-peer/

## Signature

```tl
notifyPeer#9fd40bd8 peer:Peer = NotifyPeer;
```

## Result type

`NotifyPeer`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| peer | Peer | — | — |  |

## Python binding

```python
from miniproto.raw.types import NotifyPeer
```

Public access: `miniproto.raw.types.NotifyPeer`.

## Result family

[`NotifyPeer`](https://edm115.github.io/miniproto/reference/telegram/types/results/notify-peer.md)

## Relationships

- Result family: [`NotifyPeer`](https://edm115.github.io/miniproto/reference/telegram/types/results/notify-peer.md)
- Related constructors: [`notifyBroadcasts`](https://edm115.github.io/miniproto/reference/telegram/types/base/notify-broadcasts.md), [`notifyChats`](https://edm115.github.io/miniproto/reference/telegram/types/base/notify-chats.md), [`notifyCommunity`](https://edm115.github.io/miniproto/reference/telegram/types/base/notify-community.md), [`notifyForumTopic`](https://edm115.github.io/miniproto/reference/telegram/types/base/notify-forum-topic.md), [`notifyUsers`](https://edm115.github.io/miniproto/reference/telegram/types/base/notify-users.md)
- Accepted by: [`updateNotifySettings`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-notify-settings.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
