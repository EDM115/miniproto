---
title: "notifyBroadcasts"
description: "Telegram type notifyBroadcasts returning NotifyPeer."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "notifyBroadcasts"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0xd612e8ef"
---

## Signature

```tl
notifyBroadcasts#d612e8ef = NotifyPeer;
```

## Result type

`NotifyPeer`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| — | — | — | — | This declaration has no parameters. |

## Python binding

```python
from miniproto.raw.types import NotifyBroadcasts
```

Public access: `miniproto.raw.types.NotifyBroadcasts`.

## Result family

[`NotifyPeer`](/reference/telegram/types/results/notify-peer/)

## Relationships

- Result family: [`NotifyPeer`](/reference/telegram/types/results/notify-peer/)
- Related constructors: [`notifyChats`](/reference/telegram/types/base/notify-chats/), [`notifyCommunity`](/reference/telegram/types/base/notify-community/), [`notifyForumTopic`](/reference/telegram/types/base/notify-forum-topic/), [`notifyPeer`](/reference/telegram/types/base/notify-peer/), [`notifyUsers`](/reference/telegram/types/base/notify-users/)
- Accepted by: [`updateNotifySettings`](/reference/telegram/types/base/update-notify-settings/)

[Schema sources](/reference/telegram/#provenance)
