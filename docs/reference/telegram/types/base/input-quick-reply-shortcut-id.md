---
title: "inputQuickReplyShortcutId"
description: "Telegram type inputQuickReplyShortcutId returning InputQuickReplyShortcut."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "inputQuickReplyShortcutId"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x01190cf1"
---

## Signature

```tl
inputQuickReplyShortcutId#01190cf1 shortcut_id:int = InputQuickReplyShortcut;
```

## Result type

`InputQuickReplyShortcut`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| shortcut_id | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import InputQuickReplyShortcutId
```

Public access: `miniproto.raw.types.InputQuickReplyShortcutId`.

## Result family

[`InputQuickReplyShortcut`](/reference/telegram/types/results/input-quick-reply-shortcut/)

## Relationships

- Result family: [`InputQuickReplyShortcut`](/reference/telegram/types/results/input-quick-reply-shortcut/)
- Related constructors: [`inputQuickReplyShortcut`](/reference/telegram/types/base/input-quick-reply-shortcut/)
- Accepted by: [`messages.forwardMessages()`](/reference/telegram/functions/messages/forward-messages/), [`messages.sendInlineBotResult()`](/reference/telegram/functions/messages/send-inline-bot-result/), [`messages.sendMedia()`](/reference/telegram/functions/messages/send-media/), [`messages.sendMessage()`](/reference/telegram/functions/messages/send-message/), [`messages.sendMultiMedia()`](/reference/telegram/functions/messages/send-multi-media/)

[Schema sources](/reference/telegram/#provenance)
