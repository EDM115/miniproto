---
title: "richMessage"
description: "Telegram type richMessage returning RichMessage."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "richMessage"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0xbaf39d8b"
---

## Signature

```tl
richMessage#baf39d8b flags:# rtl:flags.0?true part:flags.1?true blocks:Vector<PageBlock> photos:Vector<Photo> documents:Vector<Document> = RichMessage;
```

## Result type

`RichMessage`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| rtl | flags.0?true | flags.0 | — |  |
| part | flags.1?true | flags.1 | — |  |
| blocks | Vector<PageBlock> | — | — |  |
| photos | Vector<Photo> | — | — |  |
| documents | Vector<Document> | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| rtl | 0 | Controlled by `flags`; present when this bit is set. |
| part | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import RichMessage
```

Public access: `miniproto.raw.types.RichMessage`.

## Result family

[`RichMessage`](/reference/telegram/types/results/rich-message/)

## Relationships

- Result family: [`RichMessage`](/reference/telegram/types/results/rich-message/)
- Accepted by: [`botInlineMessageRichMessage`](/reference/telegram/types/base/bot-inline-message-rich-message/), [`draftMessage`](/reference/telegram/types/base/draft-message/), [`ephemeralMessage`](/reference/telegram/types/base/ephemeral-message/), [`message`](/reference/telegram/types/base/message/), [`messages.composedRichMessageWithAI`](/reference/telegram/types/messages/composed-rich-message-with-ai/), [`messages.translatedRichMessage`](/reference/telegram/types/messages/translated-rich-message/), [`sendMessageRichMessageDraftAction`](/reference/telegram/types/base/send-message-rich-message-draft-action/)

[Schema sources](/reference/telegram/#provenance)
