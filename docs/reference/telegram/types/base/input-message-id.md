---
title: "inputMessageID"
description: "Telegram type inputMessageID returning InputMessage."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "inputMessageID"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0xa676a322"
---

## Signature

```tl
inputMessageID#a676a322 id:int = InputMessage;
```

## Result type

`InputMessage`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| id | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import InputMessageID
```

Public access: `miniproto.raw.types.InputMessageID`.

## Result family

[`InputMessage`](/reference/telegram/types/results/input-message/)

## Relationships

- Result family: [`InputMessage`](/reference/telegram/types/results/input-message/)
- Related constructors: [`inputMessageCallbackQuery`](/reference/telegram/types/base/input-message-callback-query/), [`inputMessagePinned`](/reference/telegram/types/base/input-message-pinned/), [`inputMessageReplyTo`](/reference/telegram/types/base/input-message-reply-to/)
- Accepted by: [`channels.getMessages()`](/reference/telegram/functions/channels/get-messages/), [`messages.getMessages()`](/reference/telegram/functions/messages/get-messages/)

[Schema sources](/reference/telegram/#provenance)
