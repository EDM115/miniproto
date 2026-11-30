---
title: "notificationSoundLocal"
description: "Telegram type notificationSoundLocal returning NotificationSound."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "notificationSoundLocal"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x830b9ae4"
---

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

[`NotificationSound`](/reference/telegram/types/results/notification-sound/)

## Relationships

- Result family: [`NotificationSound`](/reference/telegram/types/results/notification-sound/)
- Related constructors: [`notificationSoundDefault`](/reference/telegram/types/base/notification-sound-default/), [`notificationSoundNone`](/reference/telegram/types/base/notification-sound-none/), [`notificationSoundRingtone`](/reference/telegram/types/base/notification-sound-ringtone/)
- Accepted by: [`inputPeerNotifySettings`](/reference/telegram/types/base/input-peer-notify-settings/), [`peerNotifySettings`](/reference/telegram/types/base/peer-notify-settings/), [`reactionsNotifySettings`](/reference/telegram/types/base/reactions-notify-settings/)

[Schema sources](/reference/telegram/#provenance)
