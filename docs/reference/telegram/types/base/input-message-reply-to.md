---
title: "inputMessageReplyTo"
description: "Telegram type inputMessageReplyTo returning InputMessage."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "inputMessageReplyTo"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0xbad88395"
---

## Signature

```tl
inputMessageReplyTo#bad88395 id:int = InputMessage;
```

## Result type

`InputMessage`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| id | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import InputMessageReplyTo
```

Public access: `miniproto.raw.types.InputMessageReplyTo`.

## Result family

[`InputMessage`](/reference/telegram/types/results/input-message/)

## Relationships

- Result family: [`InputMessage`](/reference/telegram/types/results/input-message/)
- Related constructors: [`inputMessageCallbackQuery`](/reference/telegram/types/base/input-message-callback-query/), [`inputMessageID`](/reference/telegram/types/base/input-message-id/), [`inputMessagePinned`](/reference/telegram/types/base/input-message-pinned/)
- Accepted by: [`channels.getMessages()`](/reference/telegram/functions/channels/get-messages/), [`messages.getMessages()`](/reference/telegram/functions/messages/get-messages/)

[Schema sources](/reference/telegram/#provenance)
