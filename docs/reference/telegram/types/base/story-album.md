---
title: "storyAlbum"
description: "Telegram type storyAlbum returning StoryAlbum."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "storyAlbum"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x9325705a"
---

## Signature

```tl
storyAlbum#9325705a flags:# album_id:int title:string icon_photo:flags.0?Photo icon_video:flags.1?Document = StoryAlbum;
```

## Result type

`StoryAlbum`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| album_id | int | — | — |  |
| title | string | — | — |  |
| icon_photo | flags.0?Photo | flags.0 | — |  |
| icon_video | flags.1?Document | flags.1 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| icon_photo | 0 | Controlled by `flags`; present when this bit is set. |
| icon_video | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import StoryAlbum
```

Public access: `miniproto.raw.types.StoryAlbum`.

## Result family

[`StoryAlbum`](/reference/telegram/types/results/story-album/)

## Relationships

- Result family: [`StoryAlbum`](/reference/telegram/types/results/story-album/)
- Accepted by: [`stories.albums`](/reference/telegram/types/stories/albums/)
- Returned by: [`stories.createAlbum()`](/reference/telegram/functions/stories/create-album/), [`stories.updateAlbum()`](/reference/telegram/functions/stories/update-album/)

[Schema sources](/reference/telegram/#provenance)
