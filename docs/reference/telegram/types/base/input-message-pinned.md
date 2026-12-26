---
title: "inputMessagePinned"
description: "Telegram type inputMessagePinned returning InputMessage."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "inputMessagePinned"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x86872538"
---

## Signature

```tl
inputMessagePinned#86872538 = InputMessage;
```

## Result type

`InputMessage`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| — | — | — | — | This declaration has no parameters. |

## Python binding

```python
from miniproto.raw.types import InputMessagePinned
```

Public access: `miniproto.raw.types.InputMessagePinned`.

## Result family

[`InputMessage`](/reference/telegram/types/results/input-message/)

## Relationships

- Result family: [`InputMessage`](/reference/telegram/types/results/input-message/)
- Related constructors: [`inputMessageCallbackQuery`](/reference/telegram/types/base/input-message-callback-query/), [`inputMessageID`](/reference/telegram/types/base/input-message-id/), [`inputMessageReplyTo`](/reference/telegram/types/base/input-message-reply-to/)
- Accepted by: [`channels.getMessages()`](/reference/telegram/functions/channels/get-messages/), [`messages.getMessages()`](/reference/telegram/functions/messages/get-messages/)

[Schema sources](/reference/telegram/#provenance)
