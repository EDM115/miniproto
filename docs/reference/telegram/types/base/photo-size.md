---
title: "photoSize"
description: "Telegram type photoSize returning PhotoSize."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "photoSize"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x75c78e60"
---

## Signature

```tl
photoSize#75c78e60 type:string w:int h:int size:int = PhotoSize;
```

## Result type

`PhotoSize`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| type | string | — | — |  |
| w | int | — | — |  |
| h | int | — | — |  |
| size | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import PhotoSize
```

Public access: `miniproto.raw.types.PhotoSize`.

## Result family

[`PhotoSize`](/reference/telegram/types/results/photo-size/)

## Relationships

- Result family: [`PhotoSize`](/reference/telegram/types/results/photo-size/)
- Related constructors: [`photoCachedSize`](/reference/telegram/types/base/photo-cached-size/), [`photoPathSize`](/reference/telegram/types/base/photo-path-size/), [`photoSizeEmpty`](/reference/telegram/types/base/photo-size-empty/), [`photoSizeProgressive`](/reference/telegram/types/base/photo-size-progressive/), [`photoStrippedSize`](/reference/telegram/types/base/photo-stripped-size/)
- Accepted by: [`document`](/reference/telegram/types/base/document/), [`messageExtendedMediaPreview`](/reference/telegram/types/base/message-extended-media-preview/), [`photo`](/reference/telegram/types/base/photo/), [`stickerSet`](/reference/telegram/types/base/sticker-set/)

[Schema sources](/reference/telegram/#provenance)
