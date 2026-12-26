# mediaAreaSuggestedReaction

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/media-area-suggested-reaction/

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

[`MediaArea`](https://edm115.github.io/miniproto/reference/telegram/types/results/media-area.md)

## Relationships

- Result family: [`MediaArea`](https://edm115.github.io/miniproto/reference/telegram/types/results/media-area.md)
- Related constructors: [`inputMediaAreaChannelPost`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-media-area-channel-post.md), [`inputMediaAreaVenue`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-media-area-venue.md), [`mediaAreaChannelPost`](https://edm115.github.io/miniproto/reference/telegram/types/base/media-area-channel-post.md), [`mediaAreaGeoPoint`](https://edm115.github.io/miniproto/reference/telegram/types/base/media-area-geo-point.md), [`mediaAreaStarGift`](https://edm115.github.io/miniproto/reference/telegram/types/base/media-area-star-gift.md), [`mediaAreaUrl`](https://edm115.github.io/miniproto/reference/telegram/types/base/media-area-url.md), [`mediaAreaVenue`](https://edm115.github.io/miniproto/reference/telegram/types/base/media-area-venue.md), [`mediaAreaWeather`](https://edm115.github.io/miniproto/reference/telegram/types/base/media-area-weather.md)
- Accepted by: [`stories.editStory()`](https://edm115.github.io/miniproto/reference/telegram/functions/stories/edit-story.md), [`stories.searchPosts()`](https://edm115.github.io/miniproto/reference/telegram/functions/stories/search-posts.md), [`stories.sendStory()`](https://edm115.github.io/miniproto/reference/telegram/functions/stories/send-story.md), [`storyItem`](https://edm115.github.io/miniproto/reference/telegram/types/base/story-item.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
