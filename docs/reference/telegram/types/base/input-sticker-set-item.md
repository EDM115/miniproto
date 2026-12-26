---
title: "inputStickerSetItem"
description: "Telegram type inputStickerSetItem returning InputStickerSetItem."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "inputStickerSetItem"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x32da9e9c"
---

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

[`InputStickerSetItem`](/reference/telegram/types/results/input-sticker-set-item/)

## Relationships

- Result family: [`InputStickerSetItem`](/reference/telegram/types/results/input-sticker-set-item/)
- Accepted by: [`stickers.addStickerToSet()`](/reference/telegram/functions/stickers/add-sticker-to-set/), [`stickers.createStickerSet()`](/reference/telegram/functions/stickers/create-sticker-set/), [`stickers.replaceSticker()`](/reference/telegram/functions/stickers/replace-sticker/)

[Schema sources](/reference/telegram/#provenance)
