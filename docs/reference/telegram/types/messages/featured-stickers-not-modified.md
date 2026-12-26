---
title: "messages.featuredStickersNotModified"
description: "Telegram type messages.featuredStickersNotModified returning messages.FeaturedStickers."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "messages.featuredStickersNotModified"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0xc6dc0c66"
---

## Signature

```tl
messages.featuredStickersNotModified#c6dc0c66 count:int = messages.FeaturedStickers;
```

## Result type

`messages.FeaturedStickers`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| count | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import MessagesFeaturedStickersNotModified
```

Public access: `miniproto.raw.types.MessagesFeaturedStickersNotModified`.

## Result family

[`messages.FeaturedStickers`](/reference/telegram/types/results/messages-featured-stickers/)

## Relationships

- Result family: [`messages.FeaturedStickers`](/reference/telegram/types/results/messages-featured-stickers/)
- Related constructors: [`messages.featuredStickers`](/reference/telegram/types/messages/featured-stickers/)
- Returned by: [`messages.getFeaturedEmojiStickers()`](/reference/telegram/functions/messages/get-featured-emoji-stickers/), [`messages.getFeaturedStickers()`](/reference/telegram/functions/messages/get-featured-stickers/), [`messages.getOldFeaturedStickers()`](/reference/telegram/functions/messages/get-old-featured-stickers/)

[Schema sources](/reference/telegram/#provenance)
