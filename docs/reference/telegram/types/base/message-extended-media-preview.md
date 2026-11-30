---
title: "messageExtendedMediaPreview"
description: "Telegram type messageExtendedMediaPreview returning MessageExtendedMedia."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "messageExtendedMediaPreview"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0xad628cc8"
---

## Signature

```tl
messageExtendedMediaPreview#ad628cc8 flags:# w:flags.0?int h:flags.0?int thumb:flags.1?PhotoSize video_duration:flags.2?int = MessageExtendedMedia;
```

## Result type

`MessageExtendedMedia`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| w | flags.0?int | flags.0 | — |  |
| h | flags.0?int | flags.0 | — |  |
| thumb | flags.1?PhotoSize | flags.1 | — |  |
| video_duration | flags.2?int | flags.2 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| w | 0 | Controlled by `flags`; present when this bit is set. |
| h | 0 | Controlled by `flags`; present when this bit is set. |
| thumb | 1 | Controlled by `flags`; present when this bit is set. |
| video_duration | 2 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import MessageExtendedMediaPreview
```

Public access: `miniproto.raw.types.MessageExtendedMediaPreview`.

## Result family

[`MessageExtendedMedia`](/reference/telegram/types/results/message-extended-media/)

## Relationships

- Result family: [`MessageExtendedMedia`](/reference/telegram/types/results/message-extended-media/)
- Related constructors: [`messageExtendedMedia`](/reference/telegram/types/base/message-extended-media/)
- Accepted by: [`messageMediaInvoice`](/reference/telegram/types/base/message-media-invoice/), [`messageMediaPaidMedia`](/reference/telegram/types/base/message-media-paid-media/), [`updateMessageExtendedMedia`](/reference/telegram/types/base/update-message-extended-media/)

[Schema sources](/reference/telegram/#provenance)
