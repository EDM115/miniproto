---
title: "receivedNotifyMessage"
description: "Telegram type receivedNotifyMessage returning ReceivedNotifyMessage."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "receivedNotifyMessage"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0xa384b779"
---

## Signature

```tl
receivedNotifyMessage#a384b779 id:int flags:int = ReceivedNotifyMessage;
```

## Result type

`ReceivedNotifyMessage`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| id | int | — | — |  |
| flags | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import ReceivedNotifyMessage
```

Public access: `miniproto.raw.types.ReceivedNotifyMessage`.

## Result family

[`ReceivedNotifyMessage`](/reference/telegram/types/results/received-notify-message/)

## Relationships

- Result family: [`ReceivedNotifyMessage`](/reference/telegram/types/results/received-notify-message/)
- Returned by: [`messages.receivedMessages()`](/reference/telegram/functions/messages/received-messages/)

[Schema sources](/reference/telegram/#provenance)
