# notifyForumTopic

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/notify-forum-topic/

## Signature

```tl
notifyForumTopic#226e6308 peer:Peer top_msg_id:int = NotifyPeer;
```

## Result type

`NotifyPeer`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| peer | Peer | — | — |  |
| top_msg_id | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import NotifyForumTopic
```

Public access: `miniproto.raw.types.NotifyForumTopic`.

## Result family

[`NotifyPeer`](https://edm115.github.io/miniproto/reference/telegram/types/results/notify-peer.md)

## Relationships

- Result family: [`NotifyPeer`](https://edm115.github.io/miniproto/reference/telegram/types/results/notify-peer.md)
- Related constructors: [`notifyBroadcasts`](https://edm115.github.io/miniproto/reference/telegram/types/base/notify-broadcasts.md), [`notifyChats`](https://edm115.github.io/miniproto/reference/telegram/types/base/notify-chats.md), [`notifyCommunity`](https://edm115.github.io/miniproto/reference/telegram/types/base/notify-community.md), [`notifyPeer`](https://edm115.github.io/miniproto/reference/telegram/types/base/notify-peer.md), [`notifyUsers`](https://edm115.github.io/miniproto/reference/telegram/types/base/notify-users.md)
- Accepted by: [`updateNotifySettings`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-notify-settings.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
