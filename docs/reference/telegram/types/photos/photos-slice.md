---
title: "photos.photosSlice"
description: "Telegram type photos.photosSlice returning photos.Photos."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "photos.photosSlice"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "photos"
layer: 238
schema_source: "tdlib"
constructor_id: "0x15051f54"
---

## Signature

```tl
photos.photosSlice#15051f54 count:int photos:Vector<Photo> users:Vector<User> = photos.Photos;
```

## Result type

`photos.Photos`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| count | int | — | — |  |
| photos | Vector<Photo> | — | — |  |
| users | Vector<User> | — | — |  |

## Python binding

```python
from miniproto.raw.types import PhotosPhotosSlice
```

Public access: `miniproto.raw.types.PhotosPhotosSlice`.

## Result family

[`photos.Photos`](/reference/telegram/types/results/photos-photos/)

## Relationships

- Result family: [`photos.Photos`](/reference/telegram/types/results/photos-photos/)
- Related constructors: [`photos.photos`](/reference/telegram/types/photos/photos/)
- Returned by: [`photos.getUserPhotos()`](/reference/telegram/functions/photos/get-user-photos/)

[Schema sources](/reference/telegram/#provenance)
