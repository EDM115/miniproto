---
title: "messages.foundStickersNotModified"
description: "Telegram type messages.foundStickersNotModified returning messages.FoundStickers."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "messages.foundStickersNotModified"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0x6010c534"
---

## Signature

```tl
messages.foundStickersNotModified#6010c534 flags:# next_offset:flags.0?int = messages.FoundStickers;
```

## Result type

`messages.FoundStickers`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| next_offset | flags.0?int | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| next_offset | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import MessagesFoundStickersNotModified
```

Public access: `miniproto.raw.types.MessagesFoundStickersNotModified`.

## Result family

[`messages.FoundStickers`](/reference/telegram/types/results/messages-found-stickers/)

## Relationships

- Result family: [`messages.FoundStickers`](/reference/telegram/types/results/messages-found-stickers/)
- Related constructors: [`messages.foundStickers`](/reference/telegram/types/messages/found-stickers/)
- Returned by: [`messages.searchStickers()`](/reference/telegram/functions/messages/search-stickers/)

[Schema sources](/reference/telegram/#provenance)
