---
title: "mediaAreaSuggestedReaction"
description: "Telegram type mediaAreaSuggestedReaction returning MediaArea."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "mediaAreaSuggestedReaction"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x14455871"
---

## Signature

```tl
mediaAreaSuggestedReaction#14455871 flags:# dark:flags.0?true flipped:flags.1?true coordinates:MediaAreaCoordinates reaction:Reaction = MediaArea;
```

## Result type

`MediaArea`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| dark | flags.0?true | flags.0 | — |  |
| flipped | flags.1?true | flags.1 | — |  |
| coordinates | MediaAreaCoordinates | — | — |  |
| reaction | Reaction | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| dark | 0 | Controlled by `flags`; present when this bit is set. |
| flipped | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import MediaAreaSuggestedReaction
```

Public access: `miniproto.raw.types.MediaAreaSuggestedReaction`.

## Result family

[`MediaArea`](/reference/telegram/types/results/media-area/)

## Relationships

- Result family: [`MediaArea`](/reference/telegram/types/results/media-area/)
- Related constructors: [`inputMediaAreaChannelPost`](/reference/telegram/types/base/input-media-area-channel-post/), [`inputMediaAreaVenue`](/reference/telegram/types/base/input-media-area-venue/), [`mediaAreaChannelPost`](/reference/telegram/types/base/media-area-channel-post/), [`mediaAreaGeoPoint`](/reference/telegram/types/base/media-area-geo-point/), [`mediaAreaStarGift`](/reference/telegram/types/base/media-area-star-gift/), [`mediaAreaUrl`](/reference/telegram/types/base/media-area-url/), [`mediaAreaVenue`](/reference/telegram/types/base/media-area-venue/), [`mediaAreaWeather`](/reference/telegram/types/base/media-area-weather/)
- Accepted by: [`stories.editStory()`](/reference/telegram/functions/stories/edit-story/), [`stories.searchPosts()`](/reference/telegram/functions/stories/search-posts/), [`stories.sendStory()`](/reference/telegram/functions/stories/send-story/), [`storyItem`](/reference/telegram/types/base/story-item/)

[Schema sources](/reference/telegram/#provenance)
