---
title: "messages.translatedRichMessage"
description: "Telegram type messages.translatedRichMessage returning messages.TranslatedRichMessage."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "messages.translatedRichMessage"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0x4203998f"
---

## Signature

```tl
messages.translatedRichMessage#4203998f result:Vector<RichMessage> = messages.TranslatedRichMessage;
```

## Result type

`messages.TranslatedRichMessage`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| result | Vector<RichMessage> | — | — |  |

## Python binding

```python
from miniproto.raw.types import MessagesTranslatedRichMessage
```

Public access: `miniproto.raw.types.MessagesTranslatedRichMessage`.

## Result family

[`messages.TranslatedRichMessage`](/reference/telegram/types/results/messages-translated-rich-message/)

## Relationships

- Result family: [`messages.TranslatedRichMessage`](/reference/telegram/types/results/messages-translated-rich-message/)
- Returned by: [`messages.translateRichMessage()`](/reference/telegram/functions/messages/translate-rich-message/)

[Schema sources](/reference/telegram/#provenance)
