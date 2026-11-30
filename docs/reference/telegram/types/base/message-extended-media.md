---
title: "messageExtendedMedia"
description: "Telegram type messageExtendedMedia returning MessageExtendedMedia."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "messageExtendedMedia"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0xee479c64"
---

## Signature

```tl
messageExtendedMedia#ee479c64 media:MessageMedia = MessageExtendedMedia;
```

## Result type

`MessageExtendedMedia`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| media | MessageMedia | — | — |  |

## Python binding

```python
from miniproto.raw.types import MessageExtendedMedia
```

Public access: `miniproto.raw.types.MessageExtendedMedia`.

## Result family

[`MessageExtendedMedia`](/reference/telegram/types/results/message-extended-media/)

## Relationships

- Result family: [`MessageExtendedMedia`](/reference/telegram/types/results/message-extended-media/)
- Related constructors: [`messageExtendedMediaPreview`](/reference/telegram/types/base/message-extended-media-preview/)
- Accepted by: [`messageMediaInvoice`](/reference/telegram/types/base/message-media-invoice/), [`messageMediaPaidMedia`](/reference/telegram/types/base/message-media-paid-media/), [`updateMessageExtendedMedia`](/reference/telegram/types/base/update-message-extended-media/)

[Schema sources](/reference/telegram/#provenance)
