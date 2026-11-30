---
title: "notifyForumTopic"
description: "Telegram type notifyForumTopic returning NotifyPeer."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "notifyForumTopic"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x226e6308"
---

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

[`NotifyPeer`](/reference/telegram/types/results/notify-peer/)

## Relationships

- Result family: [`NotifyPeer`](/reference/telegram/types/results/notify-peer/)
- Related constructors: [`notifyBroadcasts`](/reference/telegram/types/base/notify-broadcasts/), [`notifyChats`](/reference/telegram/types/base/notify-chats/), [`notifyCommunity`](/reference/telegram/types/base/notify-community/), [`notifyPeer`](/reference/telegram/types/base/notify-peer/), [`notifyUsers`](/reference/telegram/types/base/notify-users/)
- Accepted by: [`updateNotifySettings`](/reference/telegram/types/base/update-notify-settings/)

[Schema sources](/reference/telegram/#provenance)
