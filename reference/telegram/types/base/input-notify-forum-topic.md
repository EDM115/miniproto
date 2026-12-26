# inputNotifyForumTopic

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/input-notify-forum-topic/

## Signature

```tl
inputNotifyForumTopic#5c467992 peer:InputPeer top_msg_id:int = InputNotifyPeer;
```

## Result type

`InputNotifyPeer`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| peer | InputPeer | — | — |  |
| top_msg_id | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import InputNotifyForumTopic
```

Public access: `miniproto.raw.types.InputNotifyForumTopic`.

## Result family

[`InputNotifyPeer`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-notify-peer.md)

## Relationships

- Result family: [`InputNotifyPeer`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-notify-peer.md)
- Related constructors: [`inputNotifyBroadcasts`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-notify-broadcasts.md), [`inputNotifyChats`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-notify-chats.md), [`inputNotifyCommunity`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-notify-community.md), [`inputNotifyPeer`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-notify-peer.md), [`inputNotifyUsers`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-notify-users.md)
- Accepted by: [`account.getNotifyExceptions()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/get-notify-exceptions.md), [`account.getNotifySettings()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/get-notify-settings.md), [`account.updateNotifySettings()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/update-notify-settings.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
