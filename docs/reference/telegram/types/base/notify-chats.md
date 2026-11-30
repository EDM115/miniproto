---
title: "notifyChats"
description: "Telegram type notifyChats returning NotifyPeer."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "notifyChats"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0xc007cec3"
---

## Signature

```tl
notifyChats#c007cec3 = NotifyPeer;
```

## Result type

`NotifyPeer`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| — | — | — | — | This declaration has no parameters. |

## Python binding

```python
from miniproto.raw.types import NotifyChats
```

Public access: `miniproto.raw.types.NotifyChats`.

## Result family

[`NotifyPeer`](/reference/telegram/types/results/notify-peer/)

## Relationships

- Result family: [`NotifyPeer`](/reference/telegram/types/results/notify-peer/)
- Related constructors: [`notifyBroadcasts`](/reference/telegram/types/base/notify-broadcasts/), [`notifyCommunity`](/reference/telegram/types/base/notify-community/), [`notifyForumTopic`](/reference/telegram/types/base/notify-forum-topic/), [`notifyPeer`](/reference/telegram/types/base/notify-peer/), [`notifyUsers`](/reference/telegram/types/base/notify-users/)
- Accepted by: [`updateNotifySettings`](/reference/telegram/types/base/update-notify-settings/)

[Schema sources](/reference/telegram/#provenance)
