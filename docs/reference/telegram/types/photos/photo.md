---
title: "photos.photo"
description: "Telegram type photos.photo returning photos.Photo."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "photos.photo"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "photos"
layer: 238
schema_source: "tdlib"
constructor_id: "0x20212ca8"
---

## Signature

```tl
photos.photo#20212ca8 photo:Photo users:Vector<User> = photos.Photo;
```

## Result type

`photos.Photo`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| photo | Photo | — | — |  |
| users | Vector<User> | — | — |  |

## Python binding

```python
from miniproto.raw.types import PhotosPhoto
```

Public access: `miniproto.raw.types.PhotosPhoto`.

## Result family

[`photos.Photo`](/reference/telegram/types/results/photos-photo/)

## Relationships

- Result family: [`photos.Photo`](/reference/telegram/types/results/photos-photo/)
- Returned by: [`photos.updateProfilePhoto()`](/reference/telegram/functions/photos/update-profile-photo/), [`photos.uploadContactProfilePhoto()`](/reference/telegram/functions/photos/upload-contact-profile-photo/), [`photos.uploadProfilePhoto()`](/reference/telegram/functions/photos/upload-profile-photo/)

[Schema sources](/reference/telegram/#provenance)
