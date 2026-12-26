---
title: "photos.photos"
description: "Telegram type photos.photos returning photos.Photos."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "photos.photos"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "photos"
layer: 238
schema_source: "tdlib"
constructor_id: "0x8dca6aa5"
---

## Signature

```tl
photos.photos#8dca6aa5 photos:Vector<Photo> users:Vector<User> = photos.Photos;
```

## Result type

`photos.Photos`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| photos | Vector<Photo> | — | — |  |
| users | Vector<User> | — | — |  |

## Python binding

```python
from miniproto.raw.types import PhotosPhotos
```

Public access: `miniproto.raw.types.PhotosPhotos`.

## Result family

[`photos.Photos`](/reference/telegram/types/results/photos-photos/)

## Relationships

- Result family: [`photos.Photos`](/reference/telegram/types/results/photos-photos/)
- Related constructors: [`photos.photosSlice`](/reference/telegram/types/photos/photos-slice/)
- Returned by: [`photos.getUserPhotos()`](/reference/telegram/functions/photos/get-user-photos/)

[Schema sources](/reference/telegram/#provenance)
