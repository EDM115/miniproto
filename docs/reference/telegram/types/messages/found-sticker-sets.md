---
title: "messages.foundStickerSets"
description: "Telegram type messages.foundStickerSets returning messages.FoundStickerSets."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "messages.foundStickerSets"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0x8af09dd2"
---

## Signature

```tl
messages.foundStickerSets#8af09dd2 hash:long sets:Vector<StickerSetCovered> = messages.FoundStickerSets;
```

## Result type

`messages.FoundStickerSets`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| hash | long | — | — |  |
| sets | Vector<StickerSetCovered> | — | — |  |

## Python binding

```python
from miniproto.raw.types import MessagesFoundStickerSets
```

Public access: `miniproto.raw.types.MessagesFoundStickerSets`.

## Result family

[`messages.FoundStickerSets`](/reference/telegram/types/results/messages-found-sticker-sets/)

## Relationships

- Result family: [`messages.FoundStickerSets`](/reference/telegram/types/results/messages-found-sticker-sets/)
- Related constructors: [`messages.foundStickerSetsNotModified`](/reference/telegram/types/messages/found-sticker-sets-not-modified/)
- Returned by: [`messages.searchEmojiStickerSets()`](/reference/telegram/functions/messages/search-emoji-sticker-sets/), [`messages.searchStickerSets()`](/reference/telegram/functions/messages/search-sticker-sets/)

[Schema sources](/reference/telegram/#provenance)
