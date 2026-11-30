---
title: "notifyUsers"
description: "Telegram type notifyUsers returning NotifyPeer."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "notifyUsers"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0xb4c83b4c"
---

## Signature

```tl
notifyUsers#b4c83b4c = NotifyPeer;
```

## Result type

`NotifyPeer`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| — | — | — | — | This declaration has no parameters. |

## Python binding

```python
from miniproto.raw.types import NotifyUsers
```

Public access: `miniproto.raw.types.NotifyUsers`.

## Result family

[`NotifyPeer`](/reference/telegram/types/results/notify-peer/)

## Relationships

- Result family: [`NotifyPeer`](/reference/telegram/types/results/notify-peer/)
- Related constructors: [`notifyBroadcasts`](/reference/telegram/types/base/notify-broadcasts/), [`notifyChats`](/reference/telegram/types/base/notify-chats/), [`notifyCommunity`](/reference/telegram/types/base/notify-community/), [`notifyForumTopic`](/reference/telegram/types/base/notify-forum-topic/), [`notifyPeer`](/reference/telegram/types/base/notify-peer/)
- Accepted by: [`updateNotifySettings`](/reference/telegram/types/base/update-notify-settings/)

[Schema sources](/reference/telegram/#provenance)
