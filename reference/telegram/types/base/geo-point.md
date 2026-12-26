# geoPoint

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/geo-point/

## Signature

```tl
geoPoint#b2a2f663 flags:# long:double lat:double access_hash:long accuracy_radius:flags.0?int = GeoPoint;
```

## Result type

`GeoPoint`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| long | double | — | — |  |
| lat | double | — | — |  |
| access_hash | long | — | — |  |
| accuracy_radius | flags.0?int | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| accuracy_radius | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import GeoPoint
```

Public access: `miniproto.raw.types.GeoPoint`.

## Result family

[`GeoPoint`](https://edm115.github.io/miniproto/reference/telegram/types/results/geo-point.md)

## Relationships

- Result family: [`GeoPoint`](https://edm115.github.io/miniproto/reference/telegram/types/results/geo-point.md)
- Related constructors: [`geoPointEmpty`](https://edm115.github.io/miniproto/reference/telegram/types/base/geo-point-empty.md)
- Accepted by: [`botInlineMessageMediaGeo`](https://edm115.github.io/miniproto/reference/telegram/types/base/bot-inline-message-media-geo.md), [`botInlineMessageMediaVenue`](https://edm115.github.io/miniproto/reference/telegram/types/base/bot-inline-message-media-venue.md), [`businessLocation`](https://edm115.github.io/miniproto/reference/telegram/types/base/business-location.md), [`channelLocation`](https://edm115.github.io/miniproto/reference/telegram/types/base/channel-location.md), [`mediaAreaGeoPoint`](https://edm115.github.io/miniproto/reference/telegram/types/base/media-area-geo-point.md), [`mediaAreaVenue`](https://edm115.github.io/miniproto/reference/telegram/types/base/media-area-venue.md), [`messageMediaGeo`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-media-geo.md), [`messageMediaGeoLive`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-media-geo-live.md), [`messageMediaVenue`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-media-venue.md), [`pageBlockMap`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-block-map.md), [`updateBotInlineQuery`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-bot-inline-query.md), [`updateBotInlineSend`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-bot-inline-send.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
