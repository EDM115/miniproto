---
title: "photoCachedSize"
description: "Telegram type photoCachedSize returning PhotoSize."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "photoCachedSize"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x021e1ad6"
---

## Signature

```tl
photoCachedSize#021e1ad6 type:string w:int h:int bytes:bytes = PhotoSize;
```

## Result type

`PhotoSize`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| type | string | — | — |  |
| w | int | — | — |  |
| h | int | — | — |  |
| bytes | bytes | — | — |  |

## Python binding

```python
from miniproto.raw.types import PhotoCachedSize
```

Public access: `miniproto.raw.types.PhotoCachedSize`.

## Result family

[`PhotoSize`](/reference/telegram/types/results/photo-size/)

## Relationships

- Result family: [`PhotoSize`](/reference/telegram/types/results/photo-size/)
- Related constructors: [`photoPathSize`](/reference/telegram/types/base/photo-path-size/), [`photoSize`](/reference/telegram/types/base/photo-size/), [`photoSizeEmpty`](/reference/telegram/types/base/photo-size-empty/), [`photoSizeProgressive`](/reference/telegram/types/base/photo-size-progressive/), [`photoStrippedSize`](/reference/telegram/types/base/photo-stripped-size/)
- Accepted by: [`document`](/reference/telegram/types/base/document/), [`messageExtendedMediaPreview`](/reference/telegram/types/base/message-extended-media-preview/), [`photo`](/reference/telegram/types/base/photo/), [`stickerSet`](/reference/telegram/types/base/sticker-set/)

[Schema sources](/reference/telegram/#provenance)
