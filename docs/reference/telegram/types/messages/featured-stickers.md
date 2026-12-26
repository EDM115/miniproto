---
title: "messages.featuredStickers"
description: "Telegram type messages.featuredStickers returning messages.FeaturedStickers."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "messages.featuredStickers"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0xbe382906"
---

## Signature

```tl
messages.featuredStickers#be382906 flags:# premium:flags.0?true hash:long count:int sets:Vector<StickerSetCovered> unread:Vector<long> = messages.FeaturedStickers;
```

## Result type

`messages.FeaturedStickers`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| premium | flags.0?true | flags.0 | — |  |
| hash | long | — | — |  |
| count | int | — | — |  |
| sets | Vector<StickerSetCovered> | — | — |  |
| unread | Vector<long> | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| premium | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import MessagesFeaturedStickers
```

Public access: `miniproto.raw.types.MessagesFeaturedStickers`.

## Result family

[`messages.FeaturedStickers`](/reference/telegram/types/results/messages-featured-stickers/)

## Relationships

- Result family: [`messages.FeaturedStickers`](/reference/telegram/types/results/messages-featured-stickers/)
- Related constructors: [`messages.featuredStickersNotModified`](/reference/telegram/types/messages/featured-stickers-not-modified/)
- Returned by: [`messages.getFeaturedEmojiStickers()`](/reference/telegram/functions/messages/get-featured-emoji-stickers/), [`messages.getFeaturedStickers()`](/reference/telegram/functions/messages/get-featured-stickers/), [`messages.getOldFeaturedStickers()`](/reference/telegram/functions/messages/get-old-featured-stickers/)

[Schema sources](/reference/telegram/#provenance)
