---
title: "messages.allStickers"
description: "Telegram type messages.allStickers returning messages.AllStickers."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "messages.allStickers"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0xcdbbcebb"
---

## Signature

```tl
messages.allStickers#cdbbcebb hash:long sets:Vector<StickerSet> = messages.AllStickers;
```

## Result type

`messages.AllStickers`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| hash | long | — | — |  |
| sets | Vector<StickerSet> | — | — |  |

## Python binding

```python
from miniproto.raw.types import MessagesAllStickers
```

Public access: `miniproto.raw.types.MessagesAllStickers`.

## Result family

[`messages.AllStickers`](/reference/telegram/types/results/messages-all-stickers/)

## Relationships

- Result family: [`messages.AllStickers`](/reference/telegram/types/results/messages-all-stickers/)
- Related constructors: [`messages.allStickersNotModified`](/reference/telegram/types/messages/all-stickers-not-modified/)
- Returned by: [`messages.getAllStickers()`](/reference/telegram/functions/messages/get-all-stickers/), [`messages.getEmojiStickers()`](/reference/telegram/functions/messages/get-emoji-stickers/), [`messages.getMaskStickers()`](/reference/telegram/functions/messages/get-mask-stickers/)

[Schema sources](/reference/telegram/#provenance)
