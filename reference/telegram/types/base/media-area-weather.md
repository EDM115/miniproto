# mediaAreaWeather

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/media-area-weather/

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

[`MediaArea`](https://edm115.github.io/miniproto/reference/telegram/types/results/media-area.md)

## Relationships

- Result family: [`MediaArea`](https://edm115.github.io/miniproto/reference/telegram/types/results/media-area.md)
- Related constructors: [`inputMediaAreaChannelPost`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-media-area-channel-post.md), [`inputMediaAreaVenue`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-media-area-venue.md), [`mediaAreaChannelPost`](https://edm115.github.io/miniproto/reference/telegram/types/base/media-area-channel-post.md), [`mediaAreaGeoPoint`](https://edm115.github.io/miniproto/reference/telegram/types/base/media-area-geo-point.md), [`mediaAreaStarGift`](https://edm115.github.io/miniproto/reference/telegram/types/base/media-area-star-gift.md), [`mediaAreaSuggestedReaction`](https://edm115.github.io/miniproto/reference/telegram/types/base/media-area-suggested-reaction.md), [`mediaAreaUrl`](https://edm115.github.io/miniproto/reference/telegram/types/base/media-area-url.md), [`mediaAreaVenue`](https://edm115.github.io/miniproto/reference/telegram/types/base/media-area-venue.md)
- Accepted by: [`stories.editStory()`](https://edm115.github.io/miniproto/reference/telegram/functions/stories/edit-story.md), [`stories.searchPosts()`](https://edm115.github.io/miniproto/reference/telegram/functions/stories/search-posts.md), [`stories.sendStory()`](https://edm115.github.io/miniproto/reference/telegram/functions/stories/send-story.md), [`storyItem`](https://edm115.github.io/miniproto/reference/telegram/types/base/story-item.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
