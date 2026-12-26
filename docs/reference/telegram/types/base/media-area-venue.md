---
title: "mediaAreaVenue"
description: "Telegram type mediaAreaVenue returning MediaArea."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "mediaAreaVenue"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0xbe82db9c"
---

## Signature

```tl
mediaAreaVenue#be82db9c coordinates:MediaAreaCoordinates geo:GeoPoint title:string address:string provider:string venue_id:string venue_type:string = MediaArea;
```

## Result type

`MediaArea`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| coordinates | MediaAreaCoordinates | — | — |  |
| geo | GeoPoint | — | — |  |
| title | string | — | — |  |
| address | string | — | — |  |
| provider | string | — | — |  |
| venue_id | string | — | — |  |
| venue_type | string | — | — |  |

## Python binding

```python
from miniproto.raw.types import MediaAreaVenue
```

Public access: `miniproto.raw.types.MediaAreaVenue`.

## Result family

[`MediaArea`](/reference/telegram/types/results/media-area/)

## Relationships

- Result family: [`MediaArea`](/reference/telegram/types/results/media-area/)
- Related constructors: [`inputMediaAreaChannelPost`](/reference/telegram/types/base/input-media-area-channel-post/), [`inputMediaAreaVenue`](/reference/telegram/types/base/input-media-area-venue/), [`mediaAreaChannelPost`](/reference/telegram/types/base/media-area-channel-post/), [`mediaAreaGeoPoint`](/reference/telegram/types/base/media-area-geo-point/), [`mediaAreaStarGift`](/reference/telegram/types/base/media-area-star-gift/), [`mediaAreaSuggestedReaction`](/reference/telegram/types/base/media-area-suggested-reaction/), [`mediaAreaUrl`](/reference/telegram/types/base/media-area-url/), [`mediaAreaWeather`](/reference/telegram/types/base/media-area-weather/)
- Accepted by: [`stories.editStory()`](/reference/telegram/functions/stories/edit-story/), [`stories.searchPosts()`](/reference/telegram/functions/stories/search-posts/), [`stories.sendStory()`](/reference/telegram/functions/stories/send-story/), [`storyItem`](/reference/telegram/types/base/story-item/)

[Schema sources](/reference/telegram/#provenance)
