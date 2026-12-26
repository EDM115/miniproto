# notifyCommunity

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/notify-community/

## Signature

```tl
notifyCommunity#be376999 community_id:long = NotifyPeer;
```

## Result type

`NotifyPeer`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| community_id | long | — | — |  |

## Python binding

```python
from miniproto.raw.types import NotifyCommunity
```

Public access: `miniproto.raw.types.NotifyCommunity`.

## Result family

[`NotifyPeer`](https://edm115.github.io/miniproto/reference/telegram/types/results/notify-peer.md)

## Relationships

- Result family: [`NotifyPeer`](https://edm115.github.io/miniproto/reference/telegram/types/results/notify-peer.md)
- Related constructors: [`notifyBroadcasts`](https://edm115.github.io/miniproto/reference/telegram/types/base/notify-broadcasts.md), [`notifyChats`](https://edm115.github.io/miniproto/reference/telegram/types/base/notify-chats.md), [`notifyForumTopic`](https://edm115.github.io/miniproto/reference/telegram/types/base/notify-forum-topic.md), [`notifyPeer`](https://edm115.github.io/miniproto/reference/telegram/types/base/notify-peer.md), [`notifyUsers`](https://edm115.github.io/miniproto/reference/telegram/types/base/notify-users.md)
- Accepted by: [`updateNotifySettings`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-notify-settings.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
