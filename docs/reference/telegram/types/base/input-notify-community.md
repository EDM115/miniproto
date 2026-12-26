---
title: "inputNotifyCommunity"
description: "Telegram type inputNotifyCommunity returning InputNotifyPeer."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "inputNotifyCommunity"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x27bb1adc"
---

## Signature

```tl
inputNotifyCommunity#27bb1adc community:InputChannel = InputNotifyPeer;
```

## Result type

`InputNotifyPeer`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| community | InputChannel | — | — |  |

## Python binding

```python
from miniproto.raw.types import InputNotifyCommunity
```

Public access: `miniproto.raw.types.InputNotifyCommunity`.

## Result family

[`InputNotifyPeer`](/reference/telegram/types/results/input-notify-peer/)

## Relationships

- Result family: [`InputNotifyPeer`](/reference/telegram/types/results/input-notify-peer/)
- Related constructors: [`inputNotifyBroadcasts`](/reference/telegram/types/base/input-notify-broadcasts/), [`inputNotifyChats`](/reference/telegram/types/base/input-notify-chats/), [`inputNotifyForumTopic`](/reference/telegram/types/base/input-notify-forum-topic/), [`inputNotifyPeer`](/reference/telegram/types/base/input-notify-peer/), [`inputNotifyUsers`](/reference/telegram/types/base/input-notify-users/)
- Accepted by: [`account.getNotifyExceptions()`](/reference/telegram/functions/account/get-notify-exceptions/), [`account.getNotifySettings()`](/reference/telegram/functions/account/get-notify-settings/), [`account.updateNotifySettings()`](/reference/telegram/functions/account/update-notify-settings/)

[Schema sources](/reference/telegram/#provenance)
