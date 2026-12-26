# notificationSoundLocal

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/notification-sound-local/

## Signature

```tl
notificationSoundLocal#830b9ae4 title:string data:string = NotificationSound;
```

## Result type

`NotificationSound`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| title | string | — | — |  |
| data | string | — | — |  |

## Python binding

```python
from miniproto.raw.types import NotificationSoundLocal
```

Public access: `miniproto.raw.types.NotificationSoundLocal`.

## Result family

[`NotificationSound`](https://edm115.github.io/miniproto/reference/telegram/types/results/notification-sound.md)

## Relationships

- Result family: [`NotificationSound`](https://edm115.github.io/miniproto/reference/telegram/types/results/notification-sound.md)
- Related constructors: [`notificationSoundDefault`](https://edm115.github.io/miniproto/reference/telegram/types/base/notification-sound-default.md), [`notificationSoundNone`](https://edm115.github.io/miniproto/reference/telegram/types/base/notification-sound-none.md), [`notificationSoundRingtone`](https://edm115.github.io/miniproto/reference/telegram/types/base/notification-sound-ringtone.md)
- Accepted by: [`inputPeerNotifySettings`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-peer-notify-settings.md), [`peerNotifySettings`](https://edm115.github.io/miniproto/reference/telegram/types/base/peer-notify-settings.md), [`reactionsNotifySettings`](https://edm115.github.io/miniproto/reference/telegram/types/base/reactions-notify-settings.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
