---
title: "inputMessageCallbackQuery"
description: "Telegram type inputMessageCallbackQuery returning InputMessage."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "inputMessageCallbackQuery"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0xacfa1a7e"
---

## Signature

```tl
inputMessageCallbackQuery#acfa1a7e id:int query_id:long = InputMessage;
```

## Result type

`InputMessage`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| id | int | — | — |  |
| query_id | long | — | — |  |

## Python binding

```python
from miniproto.raw.types import InputMessageCallbackQuery
```

Public access: `miniproto.raw.types.InputMessageCallbackQuery`.

## Result family

[`InputMessage`](/reference/telegram/types/results/input-message/)

## Relationships

- Result family: [`InputMessage`](/reference/telegram/types/results/input-message/)
- Related constructors: [`inputMessageID`](/reference/telegram/types/base/input-message-id/), [`inputMessagePinned`](/reference/telegram/types/base/input-message-pinned/), [`inputMessageReplyTo`](/reference/telegram/types/base/input-message-reply-to/)
- Accepted by: [`channels.getMessages()`](/reference/telegram/functions/channels/get-messages/), [`messages.getMessages()`](/reference/telegram/functions/messages/get-messages/)

[Schema sources](/reference/telegram/#provenance)
