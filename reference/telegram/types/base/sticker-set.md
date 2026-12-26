# stickerSet

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/sticker-set/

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

[`StickerSet`](https://edm115.github.io/miniproto/reference/telegram/types/results/sticker-set.md)

## Relationships

- Result family: [`StickerSet`](https://edm115.github.io/miniproto/reference/telegram/types/results/sticker-set.md)
- Accepted by: [`channelFull`](https://edm115.github.io/miniproto/reference/telegram/types/base/channel-full.md), [`messages.allStickers`](https://edm115.github.io/miniproto/reference/telegram/types/messages/all-stickers.md), [`messages.stickerSet`](https://edm115.github.io/miniproto/reference/telegram/types/messages/sticker-set.md), [`stickerSetCovered`](https://edm115.github.io/miniproto/reference/telegram/types/base/sticker-set-covered.md), [`stickerSetFullCovered`](https://edm115.github.io/miniproto/reference/telegram/types/base/sticker-set-full-covered.md), [`stickerSetMultiCovered`](https://edm115.github.io/miniproto/reference/telegram/types/base/sticker-set-multi-covered.md), [`stickerSetNoCovered`](https://edm115.github.io/miniproto/reference/telegram/types/base/sticker-set-no-covered.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
