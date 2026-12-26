---
title: "inputRichMessageHTML"
description: "Telegram type inputRichMessageHTML returning InputRichMessage."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "inputRichMessageHTML"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0xdacb836a"
---

## Signature

```tl
inputRichMessageHTML#dacb836a flags:# rtl:flags.0?true noautolink:flags.1?true html:string files:flags.2?Vector<InputRichFile> = InputRichMessage;
```

## Result type

`InputRichMessage`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| rtl | flags.0?true | flags.0 | — |  |
| noautolink | flags.1?true | flags.1 | — |  |
| html | string | — | — |  |
| files | flags.2?Vector<InputRichFile> | flags.2 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| rtl | 0 | Controlled by `flags`; present when this bit is set. |
| noautolink | 1 | Controlled by `flags`; present when this bit is set. |
| files | 2 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import InputRichMessageHTML
```

Public access: `miniproto.raw.types.InputRichMessageHTML`.

## Result family

[`InputRichMessage`](/reference/telegram/types/results/input-rich-message/)

## Relationships

- Result family: [`InputRichMessage`](/reference/telegram/types/results/input-rich-message/)
- Related constructors: [`inputRichMessage`](/reference/telegram/types/base/input-rich-message/), [`inputRichMessageMarkdown`](/reference/telegram/types/base/input-rich-message-markdown/)
- Accepted by: [`ephemeral.editMessage()`](/reference/telegram/functions/ephemeral/edit-message/), [`ephemeral.sendMessage()`](/reference/telegram/functions/ephemeral/send-message/), [`messages.composeRichMessageWithAI()`](/reference/telegram/functions/messages/compose-rich-message-with-ai/), [`messages.editInlineBotMessage()`](/reference/telegram/functions/messages/edit-inline-bot-message/), [`messages.editMessage()`](/reference/telegram/functions/messages/edit-message/), [`messages.saveDraft()`](/reference/telegram/functions/messages/save-draft/), [`messages.sendMessage()`](/reference/telegram/functions/messages/send-message/), [`messages.translateRichMessage()`](/reference/telegram/functions/messages/translate-rich-message/), [`inputBotInlineMessageRichMessage`](/reference/telegram/types/base/input-bot-inline-message-rich-message/), [`inputSendMessageRichMessageDraftAction`](/reference/telegram/types/base/input-send-message-rich-message-draft-action/)

[Schema sources](/reference/telegram/#provenance)
