---
title: "inputNotifyChats"
description: "Telegram type inputNotifyChats returning InputNotifyPeer."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "inputNotifyChats"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x4a95e84e"
---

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

[`InputNotifyPeer`](/reference/telegram/types/results/input-notify-peer/)

## Relationships

- Result family: [`InputNotifyPeer`](/reference/telegram/types/results/input-notify-peer/)
- Related constructors: [`inputNotifyBroadcasts`](/reference/telegram/types/base/input-notify-broadcasts/), [`inputNotifyCommunity`](/reference/telegram/types/base/input-notify-community/), [`inputNotifyForumTopic`](/reference/telegram/types/base/input-notify-forum-topic/), [`inputNotifyPeer`](/reference/telegram/types/base/input-notify-peer/), [`inputNotifyUsers`](/reference/telegram/types/base/input-notify-users/)
- Accepted by: [`account.getNotifyExceptions()`](/reference/telegram/functions/account/get-notify-exceptions/), [`account.getNotifySettings()`](/reference/telegram/functions/account/get-notify-settings/), [`account.updateNotifySettings()`](/reference/telegram/functions/account/update-notify-settings/)

[Schema sources](/reference/telegram/#provenance)
