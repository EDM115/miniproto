---
title: "inputNotifyUsers"
description: "Telegram type inputNotifyUsers returning InputNotifyPeer."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "inputNotifyUsers"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x193b4417"
---

## Signature

```tl
inputNotifyUsers#193b4417 = InputNotifyPeer;
```

## Result type

`InputNotifyPeer`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| — | — | — | — | This declaration has no parameters. |

## Python binding

```python
from miniproto.raw.types import InputNotifyUsers
```

Public access: `miniproto.raw.types.InputNotifyUsers`.

## Result family

[`InputNotifyPeer`](/reference/telegram/types/results/input-notify-peer/)

## Relationships

- Result family: [`InputNotifyPeer`](/reference/telegram/types/results/input-notify-peer/)
- Related constructors: [`inputNotifyBroadcasts`](/reference/telegram/types/base/input-notify-broadcasts/), [`inputNotifyChats`](/reference/telegram/types/base/input-notify-chats/), [`inputNotifyCommunity`](/reference/telegram/types/base/input-notify-community/), [`inputNotifyForumTopic`](/reference/telegram/types/base/input-notify-forum-topic/), [`inputNotifyPeer`](/reference/telegram/types/base/input-notify-peer/)
- Accepted by: [`account.getNotifyExceptions()`](/reference/telegram/functions/account/get-notify-exceptions/), [`account.getNotifySettings()`](/reference/telegram/functions/account/get-notify-settings/), [`account.updateNotifySettings()`](/reference/telegram/functions/account/update-notify-settings/)

[Schema sources](/reference/telegram/#provenance)
