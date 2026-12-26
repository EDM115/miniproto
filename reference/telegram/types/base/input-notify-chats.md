# inputNotifyChats

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/input-notify-chats/

## Signature

```tl
inputNotifyChats#4a95e84e = InputNotifyPeer;
```

## Result type

`InputNotifyPeer`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| — | — | — | — | This declaration has no parameters. |

## Python binding

```python
from miniproto.raw.types import InputNotifyChats
```

Public access: `miniproto.raw.types.InputNotifyChats`.

## Result family

[`InputNotifyPeer`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-notify-peer.md)

## Relationships

- Result family: [`InputNotifyPeer`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-notify-peer.md)
- Related constructors: [`inputNotifyBroadcasts`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-notify-broadcasts.md), [`inputNotifyCommunity`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-notify-community.md), [`inputNotifyForumTopic`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-notify-forum-topic.md), [`inputNotifyPeer`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-notify-peer.md), [`inputNotifyUsers`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-notify-users.md)
- Accepted by: [`account.getNotifyExceptions()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/get-notify-exceptions.md), [`account.getNotifySettings()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/get-notify-settings.md), [`account.updateNotifySettings()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/update-notify-settings.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
