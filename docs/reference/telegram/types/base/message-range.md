---
title: "messageRange"
description: "Telegram type messageRange returning MessageRange."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "messageRange"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x0ae30253"
---

## Signature

```tl
messageRange#0ae30253 min_id:int max_id:int = MessageRange;
```

## Result type

`MessageRange`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| min_id | int | — | — |  |
| max_id | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import MessageRange
```

Public access: `miniproto.raw.types.MessageRange`.

## Result family

[`MessageRange`](/reference/telegram/types/results/message-range/)

## Relationships

- Result family: [`MessageRange`](/reference/telegram/types/results/message-range/)
- Accepted by: [`invokeWithMessagesRange()`](/reference/telegram/functions/base/invoke-with-messages-range/), [`channelMessagesFilter`](/reference/telegram/types/base/channel-messages-filter/)
- Returned by: [`messages.getSplitRanges()`](/reference/telegram/functions/messages/get-split-ranges/)

[Schema sources](/reference/telegram/#provenance)
