# inputGeoPoint

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/input-geo-point/

## Signature

```tl
inputGeoPoint#48222faf flags:# lat:double long:double accuracy_radius:flags.0?int = InputGeoPoint;
```

## Result type

`InputGeoPoint`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| lat | double | — | — |  |
| long | double | — | — |  |
| accuracy_radius | flags.0?int | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| accuracy_radius | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import InputGeoPoint
```

Public access: `miniproto.raw.types.InputGeoPoint`.

## Result family

[`InputGeoPoint`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-geo-point.md)

## Relationships

- Result family: [`InputGeoPoint`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-geo-point.md)
- Related constructors: [`inputGeoPointEmpty`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-geo-point-empty.md)
- Accepted by: [`account.updateBusinessLocation()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/update-business-location.md), [`channels.createChannel()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/create-channel.md), [`channels.editLocation()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/edit-location.md), [`contacts.getLocated()`](https://edm115.github.io/miniproto/reference/telegram/functions/contacts/get-located.md), [`messages.getInlineBotResults()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-inline-bot-results.md), [`inputBotInlineMessageMediaGeo`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-bot-inline-message-media-geo.md), [`inputBotInlineMessageMediaVenue`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-bot-inline-message-media-venue.md), [`inputMediaGeoLive`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-media-geo-live.md), [`inputMediaGeoPoint`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-media-geo-point.md), [`inputMediaVenue`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-media-venue.md), [`inputPageBlockMap`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-page-block-map.md), [`inputWebFileGeoPointLocation`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-web-file-geo-point-location.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
