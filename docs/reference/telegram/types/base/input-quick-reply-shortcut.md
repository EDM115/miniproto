---
title: "inputQuickReplyShortcut"
description: "Telegram type inputQuickReplyShortcut returning InputQuickReplyShortcut."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "inputQuickReplyShortcut"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x24596d41"
---

## Signature

```tl
inputQuickReplyShortcut#24596d41 shortcut:string = InputQuickReplyShortcut;
```

## Result type

`InputQuickReplyShortcut`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| shortcut | string | — | — |  |

## Python binding

```python
from miniproto.raw.types import InputQuickReplyShortcut
```

Public access: `miniproto.raw.types.InputQuickReplyShortcut`.

## Result family

[`InputQuickReplyShortcut`](/reference/telegram/types/results/input-quick-reply-shortcut/)

## Relationships

- Result family: [`InputQuickReplyShortcut`](/reference/telegram/types/results/input-quick-reply-shortcut/)
- Related constructors: [`inputQuickReplyShortcutId`](/reference/telegram/types/base/input-quick-reply-shortcut-id/)
- Accepted by: [`messages.forwardMessages()`](/reference/telegram/functions/messages/forward-messages/), [`messages.sendInlineBotResult()`](/reference/telegram/functions/messages/send-inline-bot-result/), [`messages.sendMedia()`](/reference/telegram/functions/messages/send-media/), [`messages.sendMessage()`](/reference/telegram/functions/messages/send-message/), [`messages.sendMultiMedia()`](/reference/telegram/functions/messages/send-multi-media/)

[Schema sources](/reference/telegram/#provenance)
