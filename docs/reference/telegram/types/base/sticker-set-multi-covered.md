---
title: "stickerSetMultiCovered"
description: "Telegram type stickerSetMultiCovered returning StickerSetCovered."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "stickerSetMultiCovered"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x3407e51b"
---

## Signature

```tl
stickerSetMultiCovered#3407e51b set:StickerSet covers:Vector<Document> = StickerSetCovered;
```

## Result type

`StickerSetCovered`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| set | StickerSet | — | — |  |
| covers | Vector<Document> | — | — |  |

## Python binding

```python
from miniproto.raw.types import StickerSetMultiCovered
```

Public access: `miniproto.raw.types.StickerSetMultiCovered`.

## Result family

[`StickerSetCovered`](/reference/telegram/types/results/sticker-set-covered/)

## Relationships

- Result family: [`StickerSetCovered`](/reference/telegram/types/results/sticker-set-covered/)
- Related constructors: [`stickerSetCovered`](/reference/telegram/types/base/sticker-set-covered/), [`stickerSetFullCovered`](/reference/telegram/types/base/sticker-set-full-covered/), [`stickerSetNoCovered`](/reference/telegram/types/base/sticker-set-no-covered/)
- Accepted by: [`messages.archivedStickers`](/reference/telegram/types/messages/archived-stickers/), [`messages.featuredStickers`](/reference/telegram/types/messages/featured-stickers/), [`messages.foundStickerSets`](/reference/telegram/types/messages/found-sticker-sets/), [`messages.myStickers`](/reference/telegram/types/messages/my-stickers/), [`messages.stickerSetInstallResultArchive`](/reference/telegram/types/messages/sticker-set-install-result-archive/), [`recentMeUrlStickerSet`](/reference/telegram/types/base/recent-me-url-sticker-set/)
- Returned by: [`messages.getAttachedStickers()`](/reference/telegram/functions/messages/get-attached-stickers/)

[Schema sources](/reference/telegram/#provenance)
