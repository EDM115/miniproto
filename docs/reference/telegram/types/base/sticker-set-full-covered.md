---
title: "stickerSetFullCovered"
description: "Telegram type stickerSetFullCovered returning StickerSetCovered."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "stickerSetFullCovered"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x40d13c0e"
---

## Signature

```tl
stickerSetFullCovered#40d13c0e set:StickerSet packs:Vector<StickerPack> keywords:Vector<StickerKeyword> documents:Vector<Document> = StickerSetCovered;
```

## Result type

`StickerSetCovered`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| set | StickerSet | — | — |  |
| packs | Vector<StickerPack> | — | — |  |
| keywords | Vector<StickerKeyword> | — | — |  |
| documents | Vector<Document> | — | — |  |

## Python binding

```python
from miniproto.raw.types import StickerSetFullCovered
```

Public access: `miniproto.raw.types.StickerSetFullCovered`.

## Result family

[`StickerSetCovered`](/reference/telegram/types/results/sticker-set-covered/)

## Relationships

- Result family: [`StickerSetCovered`](/reference/telegram/types/results/sticker-set-covered/)
- Related constructors: [`stickerSetCovered`](/reference/telegram/types/base/sticker-set-covered/), [`stickerSetMultiCovered`](/reference/telegram/types/base/sticker-set-multi-covered/), [`stickerSetNoCovered`](/reference/telegram/types/base/sticker-set-no-covered/)
- Accepted by: [`messages.archivedStickers`](/reference/telegram/types/messages/archived-stickers/), [`messages.featuredStickers`](/reference/telegram/types/messages/featured-stickers/), [`messages.foundStickerSets`](/reference/telegram/types/messages/found-sticker-sets/), [`messages.myStickers`](/reference/telegram/types/messages/my-stickers/), [`messages.stickerSetInstallResultArchive`](/reference/telegram/types/messages/sticker-set-install-result-archive/), [`recentMeUrlStickerSet`](/reference/telegram/types/base/recent-me-url-sticker-set/)
- Returned by: [`messages.getAttachedStickers()`](/reference/telegram/functions/messages/get-attached-stickers/)

[Schema sources](/reference/telegram/#provenance)
