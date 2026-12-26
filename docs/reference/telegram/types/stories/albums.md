---
title: "stories.albums"
description: "Telegram type stories.albums returning stories.Albums."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "stories.albums"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "stories"
layer: 238
schema_source: "tdlib"
constructor_id: "0xc3987a3a"
---

## Signature

```tl
stories.albums#c3987a3a hash:long albums:Vector<StoryAlbum> = stories.Albums;
```

## Result type

`stories.Albums`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| hash | long | — | — |  |
| albums | Vector<StoryAlbum> | — | — |  |

## Python binding

```python
from miniproto.raw.types import StoriesAlbums
```

Public access: `miniproto.raw.types.StoriesAlbums`.

## Result family

[`stories.Albums`](/reference/telegram/types/results/stories-albums/)

## Relationships

- Result family: [`stories.Albums`](/reference/telegram/types/results/stories-albums/)
- Related constructors: [`stories.albumsNotModified`](/reference/telegram/types/stories/albums-not-modified/)
- Returned by: [`stories.getAlbums()`](/reference/telegram/functions/stories/get-albums/)

[Schema sources](/reference/telegram/#provenance)
