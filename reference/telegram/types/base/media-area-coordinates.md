# mediaAreaCoordinates

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/media-area-coordinates/

## Signature

```tl
mediaAreaCoordinates#cfc9e002 flags:# x:double y:double w:double h:double rotation:double radius:flags.0?double = MediaAreaCoordinates;
```

## Result type

`MediaAreaCoordinates`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| x | double | — | — |  |
| y | double | — | — |  |
| w | double | — | — |  |
| h | double | — | — |  |
| rotation | double | — | — |  |
| radius | flags.0?double | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| radius | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import MediaAreaCoordinates
```

Public access: `miniproto.raw.types.MediaAreaCoordinates`.

## Result family

[`MediaAreaCoordinates`](https://edm115.github.io/miniproto/reference/telegram/types/results/media-area-coordinates.md)

## Relationships

- Result family: [`MediaAreaCoordinates`](https://edm115.github.io/miniproto/reference/telegram/types/results/media-area-coordinates.md)
- Accepted by: [`inputMediaAreaChannelPost`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-media-area-channel-post.md), [`inputMediaAreaVenue`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-media-area-venue.md), [`inputWalletCardSticker`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-wallet-card-sticker.md), [`mediaAreaChannelPost`](https://edm115.github.io/miniproto/reference/telegram/types/base/media-area-channel-post.md), [`mediaAreaGeoPoint`](https://edm115.github.io/miniproto/reference/telegram/types/base/media-area-geo-point.md), [`mediaAreaStarGift`](https://edm115.github.io/miniproto/reference/telegram/types/base/media-area-star-gift.md), [`mediaAreaSuggestedReaction`](https://edm115.github.io/miniproto/reference/telegram/types/base/media-area-suggested-reaction.md), [`mediaAreaUrl`](https://edm115.github.io/miniproto/reference/telegram/types/base/media-area-url.md), [`mediaAreaVenue`](https://edm115.github.io/miniproto/reference/telegram/types/base/media-area-venue.md), [`mediaAreaWeather`](https://edm115.github.io/miniproto/reference/telegram/types/base/media-area-weather.md), [`wallet.cardSticker`](https://edm115.github.io/miniproto/reference/telegram/types/wallet/card-sticker.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
