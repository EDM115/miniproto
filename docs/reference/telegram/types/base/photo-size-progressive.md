---
title: "photoSizeProgressive"
description: "Telegram type photoSizeProgressive returning PhotoSize."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "photoSizeProgressive"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0xfa3efb95"
---

## Signature

```tl
photoSizeProgressive#fa3efb95 type:string w:int h:int sizes:Vector<int> = PhotoSize;
```

## Result type

`PhotoSize`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| type | string | — | — |  |
| w | int | — | — |  |
| h | int | — | — |  |
| sizes | Vector<int> | — | — |  |

## Python binding

```python
from miniproto.raw.types import PhotoSizeProgressive
```

Public access: `miniproto.raw.types.PhotoSizeProgressive`.

## Result family

[`PhotoSize`](/reference/telegram/types/results/photo-size/)

## Relationships

- Result family: [`PhotoSize`](/reference/telegram/types/results/photo-size/)
- Related constructors: [`photoCachedSize`](/reference/telegram/types/base/photo-cached-size/), [`photoPathSize`](/reference/telegram/types/base/photo-path-size/), [`photoSize`](/reference/telegram/types/base/photo-size/), [`photoSizeEmpty`](/reference/telegram/types/base/photo-size-empty/), [`photoStrippedSize`](/reference/telegram/types/base/photo-stripped-size/)
- Accepted by: [`document`](/reference/telegram/types/base/document/), [`messageExtendedMediaPreview`](/reference/telegram/types/base/message-extended-media-preview/), [`photo`](/reference/telegram/types/base/photo/), [`stickerSet`](/reference/telegram/types/base/sticker-set/)

[Schema sources](/reference/telegram/#provenance)
