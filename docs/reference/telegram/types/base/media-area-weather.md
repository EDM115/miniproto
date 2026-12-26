---
title: "mediaAreaWeather"
description: "Telegram type mediaAreaWeather returning MediaArea."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "mediaAreaWeather"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x49a6549c"
---

## Signature

```tl
mediaAreaWeather#49a6549c coordinates:MediaAreaCoordinates emoji:string temperature_c:double color:int = MediaArea;
```

## Result type

`MediaArea`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| coordinates | MediaAreaCoordinates | — | — |  |
| emoji | string | — | — |  |
| temperature_c | double | — | — |  |
| color | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import MediaAreaWeather
```

Public access: `miniproto.raw.types.MediaAreaWeather`.

## Result family

[`MediaArea`](/reference/telegram/types/results/media-area/)

## Relationships

- Result family: [`MediaArea`](/reference/telegram/types/results/media-area/)
- Related constructors: [`inputMediaAreaChannelPost`](/reference/telegram/types/base/input-media-area-channel-post/), [`inputMediaAreaVenue`](/reference/telegram/types/base/input-media-area-venue/), [`mediaAreaChannelPost`](/reference/telegram/types/base/media-area-channel-post/), [`mediaAreaGeoPoint`](/reference/telegram/types/base/media-area-geo-point/), [`mediaAreaStarGift`](/reference/telegram/types/base/media-area-star-gift/), [`mediaAreaSuggestedReaction`](/reference/telegram/types/base/media-area-suggested-reaction/), [`mediaAreaUrl`](/reference/telegram/types/base/media-area-url/), [`mediaAreaVenue`](/reference/telegram/types/base/media-area-venue/)
- Accepted by: [`stories.editStory()`](/reference/telegram/functions/stories/edit-story/), [`stories.searchPosts()`](/reference/telegram/functions/stories/search-posts/), [`stories.sendStory()`](/reference/telegram/functions/stories/send-story/), [`storyItem`](/reference/telegram/types/base/story-item/)

[Schema sources](/reference/telegram/#provenance)
