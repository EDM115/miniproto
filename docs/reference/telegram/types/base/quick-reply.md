---
title: "quickReply"
description: "Telegram type quickReply returning QuickReply."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "quickReply"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x0697102b"
---

## Signature

```tl
quickReply#0697102b shortcut_id:int shortcut:string top_message:int count:int = QuickReply;
```

## Result type

`QuickReply`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| shortcut_id | int | — | — |  |
| shortcut | string | — | — |  |
| top_message | int | — | — |  |
| count | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import QuickReply
```

Public access: `miniproto.raw.types.QuickReply`.

## Result family

[`QuickReply`](/reference/telegram/types/results/quick-reply/)

## Relationships

- Result family: [`QuickReply`](/reference/telegram/types/results/quick-reply/)
- Accepted by: [`messages.quickReplies`](/reference/telegram/types/messages/quick-replies/), [`updateNewQuickReply`](/reference/telegram/types/base/update-new-quick-reply/), [`updateQuickReplies`](/reference/telegram/types/base/update-quick-replies/)

[Schema sources](/reference/telegram/#provenance)
