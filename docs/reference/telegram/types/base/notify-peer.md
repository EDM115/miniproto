---
title: "notifyPeer"
description: "Telegram type notifyPeer returning NotifyPeer."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "notifyPeer"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x9fd40bd8"
---

## Signature

```tl
notifyPeer#9fd40bd8 peer:Peer = NotifyPeer;
```

## Result type

`NotifyPeer`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| peer | Peer | — | — |  |

## Python binding

```python
from miniproto.raw.types import NotifyPeer
```

Public access: `miniproto.raw.types.NotifyPeer`.

## Result family

[`NotifyPeer`](/reference/telegram/types/results/notify-peer/)

## Relationships

- Result family: [`NotifyPeer`](/reference/telegram/types/results/notify-peer/)
- Related constructors: [`notifyBroadcasts`](/reference/telegram/types/base/notify-broadcasts/), [`notifyChats`](/reference/telegram/types/base/notify-chats/), [`notifyCommunity`](/reference/telegram/types/base/notify-community/), [`notifyForumTopic`](/reference/telegram/types/base/notify-forum-topic/), [`notifyUsers`](/reference/telegram/types/base/notify-users/)
- Accepted by: [`updateNotifySettings`](/reference/telegram/types/base/update-notify-settings/)

[Schema sources](/reference/telegram/#provenance)
