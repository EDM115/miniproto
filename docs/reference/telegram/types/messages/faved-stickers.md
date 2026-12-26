---
title: "messages.favedStickers"
description: "Telegram type messages.favedStickers returning messages.FavedStickers."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "messages.favedStickers"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0x2cb51097"
---

## Signature

```tl
messages.favedStickers#2cb51097 hash:long packs:Vector<StickerPack> stickers:Vector<Document> = messages.FavedStickers;
```

## Result type

`messages.FavedStickers`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| hash | long | — | — |  |
| packs | Vector<StickerPack> | — | — |  |
| stickers | Vector<Document> | — | — |  |

## Python binding

```python
from miniproto.raw.types import MessagesFavedStickers
```

Public access: `miniproto.raw.types.MessagesFavedStickers`.

## Result family

[`messages.FavedStickers`](/reference/telegram/types/results/messages-faved-stickers/)

## Relationships

- Result family: [`messages.FavedStickers`](/reference/telegram/types/results/messages-faved-stickers/)
- Related constructors: [`messages.favedStickersNotModified`](/reference/telegram/types/messages/faved-stickers-not-modified/)
- Returned by: [`messages.getFavedStickers()`](/reference/telegram/functions/messages/get-faved-stickers/)

[Schema sources](/reference/telegram/#provenance)
