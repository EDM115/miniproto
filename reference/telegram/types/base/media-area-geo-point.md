# mediaAreaGeoPoint

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/media-area-geo-point/

## Signature

```tl
mediaAreaGeoPoint#cad5452d flags:# coordinates:MediaAreaCoordinates geo:GeoPoint address:flags.0?GeoPointAddress = MediaArea;
```

## Result type

`MediaArea`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| coordinates | MediaAreaCoordinates | — | — |  |
| geo | GeoPoint | — | — |  |
| address | flags.0?GeoPointAddress | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| address | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import MediaAreaGeoPoint
```

Public access: `miniproto.raw.types.MediaAreaGeoPoint`.

## Result family

[`MediaArea`](https://edm115.github.io/miniproto/reference/telegram/types/results/media-area.md)

## Relationships

- Result family: [`MediaArea`](https://edm115.github.io/miniproto/reference/telegram/types/results/media-area.md)
- Related constructors: [`inputMediaAreaChannelPost`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-media-area-channel-post.md), [`inputMediaAreaVenue`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-media-area-venue.md), [`mediaAreaChannelPost`](https://edm115.github.io/miniproto/reference/telegram/types/base/media-area-channel-post.md), [`mediaAreaStarGift`](https://edm115.github.io/miniproto/reference/telegram/types/base/media-area-star-gift.md), [`mediaAreaSuggestedReaction`](https://edm115.github.io/miniproto/reference/telegram/types/base/media-area-suggested-reaction.md), [`mediaAreaUrl`](https://edm115.github.io/miniproto/reference/telegram/types/base/media-area-url.md), [`mediaAreaVenue`](https://edm115.github.io/miniproto/reference/telegram/types/base/media-area-venue.md), [`mediaAreaWeather`](https://edm115.github.io/miniproto/reference/telegram/types/base/media-area-weather.md)
- Accepted by: [`stories.editStory()`](https://edm115.github.io/miniproto/reference/telegram/functions/stories/edit-story.md), [`stories.searchPosts()`](https://edm115.github.io/miniproto/reference/telegram/functions/stories/search-posts.md), [`stories.sendStory()`](https://edm115.github.io/miniproto/reference/telegram/functions/stories/send-story.md), [`storyItem`](https://edm115.github.io/miniproto/reference/telegram/types/base/story-item.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
