---
title: "stickerSet"
description: "Telegram type stickerSet returning StickerSet."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "stickerSet"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x2dd14edc"
---

## Signature

```tl
stickerSet#2dd14edc flags:# archived:flags.1?true official:flags.2?true masks:flags.3?true emojis:flags.7?true text_color:flags.9?true channel_emoji_status:flags.10?true creator:flags.11?true installed_date:flags.0?int id:long access_hash:long title:string short_name:string thumbs:flags.4?Vector<PhotoSize> thumb_dc_id:flags.4?int thumb_version:flags.4?int thumb_document_id:flags.8?long count:int hash:int = StickerSet;
```

## Result type

`StickerSet`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| archived | flags.1?true | flags.1 | — |  |
| official | flags.2?true | flags.2 | — |  |
| masks | flags.3?true | flags.3 | — |  |
| emojis | flags.7?true | flags.7 | — |  |
| text_color | flags.9?true | flags.9 | — |  |
| channel_emoji_status | flags.10?true | flags.10 | — |  |
| creator | flags.11?true | flags.11 | — |  |
| installed_date | flags.0?int | flags.0 | — |  |
| id | long | — | — |  |
| access_hash | long | — | — |  |
| title | string | — | — |  |
| short_name | string | — | — |  |
| thumbs | flags.4?Vector<PhotoSize> | flags.4 | — |  |
| thumb_dc_id | flags.4?int | flags.4 | — |  |
| thumb_version | flags.4?int | flags.4 | — |  |
| thumb_document_id | flags.8?long | flags.8 | — |  |
| count | int | — | — |  |
| hash | int | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| archived | 1 | Controlled by `flags`; present when this bit is set. |
| official | 2 | Controlled by `flags`; present when this bit is set. |
| masks | 3 | Controlled by `flags`; present when this bit is set. |
| emojis | 7 | Controlled by `flags`; present when this bit is set. |
| text_color | 9 | Controlled by `flags`; present when this bit is set. |
| channel_emoji_status | 10 | Controlled by `flags`; present when this bit is set. |
| creator | 11 | Controlled by `flags`; present when this bit is set. |
| installed_date | 0 | Controlled by `flags`; present when this bit is set. |
| thumbs | 4 | Controlled by `flags`; present when this bit is set. |
| thumb_dc_id | 4 | Controlled by `flags`; present when this bit is set. |
| thumb_version | 4 | Controlled by `flags`; present when this bit is set. |
| thumb_document_id | 8 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import StickerSet
```

Public access: `miniproto.raw.types.StickerSet`.

## Result family

[`StickerSet`](/reference/telegram/types/results/sticker-set/)

## Relationships

- Result family: [`StickerSet`](/reference/telegram/types/results/sticker-set/)
- Accepted by: [`channelFull`](/reference/telegram/types/base/channel-full/), [`messages.allStickers`](/reference/telegram/types/messages/all-stickers/), [`messages.stickerSet`](/reference/telegram/types/messages/sticker-set/), [`stickerSetCovered`](/reference/telegram/types/base/sticker-set-covered/), [`stickerSetFullCovered`](/reference/telegram/types/base/sticker-set-full-covered/), [`stickerSetMultiCovered`](/reference/telegram/types/base/sticker-set-multi-covered/), [`stickerSetNoCovered`](/reference/telegram/types/base/sticker-set-no-covered/)

[Schema sources](/reference/telegram/#provenance)
