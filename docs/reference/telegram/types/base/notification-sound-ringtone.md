---
title: "notificationSoundRingtone"
description: "Telegram type notificationSoundRingtone returning NotificationSound."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "notificationSoundRingtone"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0xff6c8049"
---

## Signature

```tl
notificationSoundRingtone#ff6c8049 id:long = NotificationSound;
```

## Result type

`NotificationSound`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| id | long | — | — |  |

## Python binding

```python
from miniproto.raw.types import NotificationSoundRingtone
```

Public access: `miniproto.raw.types.NotificationSoundRingtone`.

## Result family

[`NotificationSound`](/reference/telegram/types/results/notification-sound/)

## Relationships

- Result family: [`NotificationSound`](/reference/telegram/types/results/notification-sound/)
- Related constructors: [`notificationSoundDefault`](/reference/telegram/types/base/notification-sound-default/), [`notificationSoundLocal`](/reference/telegram/types/base/notification-sound-local/), [`notificationSoundNone`](/reference/telegram/types/base/notification-sound-none/)
- Accepted by: [`inputPeerNotifySettings`](/reference/telegram/types/base/input-peer-notify-settings/), [`peerNotifySettings`](/reference/telegram/types/base/peer-notify-settings/), [`reactionsNotifySettings`](/reference/telegram/types/base/reactions-notify-settings/)

[Schema sources](/reference/telegram/#provenance)
