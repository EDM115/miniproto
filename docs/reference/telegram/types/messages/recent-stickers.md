---
title: "messages.recentStickers"
description: "Telegram type messages.recentStickers returning messages.RecentStickers."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "messages.recentStickers"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0x88d37c56"
---

## Signature

```tl
messages.recentStickers#88d37c56 hash:long packs:Vector<StickerPack> stickers:Vector<Document> dates:Vector<int> = messages.RecentStickers;
```

## Result type

`messages.RecentStickers`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| hash | long | — | — |  |
| packs | Vector<StickerPack> | — | — |  |
| stickers | Vector<Document> | — | — |  |
| dates | Vector<int> | — | — |  |

## Python binding

```python
from miniproto.raw.types import MessagesRecentStickers
```

Public access: `miniproto.raw.types.MessagesRecentStickers`.

## Result family

[`messages.RecentStickers`](/reference/telegram/types/results/messages-recent-stickers/)

## Relationships

- Result family: [`messages.RecentStickers`](/reference/telegram/types/results/messages-recent-stickers/)
- Related constructors: [`messages.recentStickersNotModified`](/reference/telegram/types/messages/recent-stickers-not-modified/)
- Returned by: [`messages.getRecentStickers()`](/reference/telegram/functions/messages/get-recent-stickers/)

[Schema sources](/reference/telegram/#provenance)
