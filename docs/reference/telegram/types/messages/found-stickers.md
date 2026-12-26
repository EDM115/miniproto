---
title: "messages.foundStickers"
description: "Telegram type messages.foundStickers returning messages.FoundStickers."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "messages.foundStickers"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0x82c9e290"
---

## Signature

```tl
messages.foundStickers#82c9e290 flags:# next_offset:flags.0?int hash:long stickers:Vector<Document> = messages.FoundStickers;
```

## Result type

`messages.FoundStickers`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| next_offset | flags.0?int | flags.0 | — |  |
| hash | long | — | — |  |
| stickers | Vector<Document> | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| next_offset | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import MessagesFoundStickers
```

Public access: `miniproto.raw.types.MessagesFoundStickers`.

## Result family

[`messages.FoundStickers`](/reference/telegram/types/results/messages-found-stickers/)

## Relationships

- Result family: [`messages.FoundStickers`](/reference/telegram/types/results/messages-found-stickers/)
- Related constructors: [`messages.foundStickersNotModified`](/reference/telegram/types/messages/found-stickers-not-modified/)
- Returned by: [`messages.searchStickers()`](/reference/telegram/functions/messages/search-stickers/)

[Schema sources](/reference/telegram/#provenance)
