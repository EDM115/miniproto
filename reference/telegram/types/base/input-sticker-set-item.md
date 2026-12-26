# inputStickerSetItem

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/input-sticker-set-item/

## Signature

```tl
inputStickerSetItem#32da9e9c flags:# document:InputDocument emoji:string mask_coords:flags.0?MaskCoords keywords:flags.1?string = InputStickerSetItem;
```

## Result type

`InputStickerSetItem`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| document | InputDocument | — | — |  |
| emoji | string | — | — |  |
| mask_coords | flags.0?MaskCoords | flags.0 | — |  |
| keywords | flags.1?string | flags.1 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| mask_coords | 0 | Controlled by `flags`; present when this bit is set. |
| keywords | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import InputStickerSetItem
```

Public access: `miniproto.raw.types.InputStickerSetItem`.

## Result family

[`InputStickerSetItem`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-sticker-set-item.md)

## Relationships

- Result family: [`InputStickerSetItem`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-sticker-set-item.md)
- Accepted by: [`stickers.addStickerToSet()`](https://edm115.github.io/miniproto/reference/telegram/functions/stickers/add-sticker-to-set.md), [`stickers.createStickerSet()`](https://edm115.github.io/miniproto/reference/telegram/functions/stickers/create-sticker-set.md), [`stickers.replaceSticker()`](https://edm115.github.io/miniproto/reference/telegram/functions/stickers/replace-sticker.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
