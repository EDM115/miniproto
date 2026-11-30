---
title: "stickerPack"
description: "Telegram type stickerPack returning StickerPack."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "stickerPack"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x12b299d4"
---

## Signature

```tl
stickerPack#12b299d4 emoticon:string documents:Vector<long> = StickerPack;
```

## Result type

`StickerPack`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| emoticon | string | — | — |  |
| documents | Vector<long> | — | — |  |

## Python binding

```python
from miniproto.raw.types import StickerPack
```

Public access: `miniproto.raw.types.StickerPack`.

## Result family

[`StickerPack`](/reference/telegram/types/results/sticker-pack/)

## Relationships

- Result family: [`StickerPack`](/reference/telegram/types/results/sticker-pack/)
- Accepted by: [`messages.favedStickers`](/reference/telegram/types/messages/faved-stickers/), [`messages.recentStickers`](/reference/telegram/types/messages/recent-stickers/), [`messages.stickerSet`](/reference/telegram/types/messages/sticker-set/), [`stickerSetFullCovered`](/reference/telegram/types/base/sticker-set-full-covered/)

[Schema sources](/reference/telegram/#provenance)
