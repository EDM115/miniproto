---
title: "maskCoords"
description: "Telegram type maskCoords returning MaskCoords."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "maskCoords"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0xaed6dbb2"
---

## Signature

```tl
maskCoords#aed6dbb2 n:int x:double y:double zoom:double = MaskCoords;
```

## Result type

`MaskCoords`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| n | int | — | — |  |
| x | double | — | — |  |
| y | double | — | — |  |
| zoom | double | — | — |  |

## Python binding

```python
from miniproto.raw.types import MaskCoords
```

Public access: `miniproto.raw.types.MaskCoords`.

## Result family

[`MaskCoords`](/reference/telegram/types/results/mask-coords/)

## Relationships

- Result family: [`MaskCoords`](/reference/telegram/types/results/mask-coords/)
- Accepted by: [`stickers.changeSticker()`](/reference/telegram/functions/stickers/change-sticker/), [`documentAttributeSticker`](/reference/telegram/types/base/document-attribute-sticker/), [`inputStickerSetItem`](/reference/telegram/types/base/input-sticker-set-item/)

[Schema sources](/reference/telegram/#provenance)
