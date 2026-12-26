---
title: "inputNotifyBroadcasts"
description: "Telegram type inputNotifyBroadcasts returning InputNotifyPeer."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "inputNotifyBroadcasts"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0xb1db7c7e"
---

## Signature

```tl
inputNotifyBroadcasts#b1db7c7e = InputNotifyPeer;
```

## Result type

`InputNotifyPeer`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| — | — | — | — | This declaration has no parameters. |

## Python binding

```python
from miniproto.raw.types import InputNotifyBroadcasts
```

Public access: `miniproto.raw.types.InputNotifyBroadcasts`.

## Result family

[`InputNotifyPeer`](/reference/telegram/types/results/input-notify-peer/)

## Relationships

- Result family: [`InputNotifyPeer`](/reference/telegram/types/results/input-notify-peer/)
- Related constructors: [`inputNotifyChats`](/reference/telegram/types/base/input-notify-chats/), [`inputNotifyCommunity`](/reference/telegram/types/base/input-notify-community/), [`inputNotifyForumTopic`](/reference/telegram/types/base/input-notify-forum-topic/), [`inputNotifyPeer`](/reference/telegram/types/base/input-notify-peer/), [`inputNotifyUsers`](/reference/telegram/types/base/input-notify-users/)
- Accepted by: [`account.getNotifyExceptions()`](/reference/telegram/functions/account/get-notify-exceptions/), [`account.getNotifySettings()`](/reference/telegram/functions/account/get-notify-settings/), [`account.updateNotifySettings()`](/reference/telegram/functions/account/update-notify-settings/)

[Schema sources](/reference/telegram/#provenance)
