---
title: "mediaAreaCoordinates"
description: "Telegram type mediaAreaCoordinates returning MediaAreaCoordinates."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "mediaAreaCoordinates"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0xcfc9e002"
---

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

[`MediaAreaCoordinates`](/reference/telegram/types/results/media-area-coordinates/)

## Relationships

- Result family: [`MediaAreaCoordinates`](/reference/telegram/types/results/media-area-coordinates/)
- Accepted by: [`inputMediaAreaChannelPost`](/reference/telegram/types/base/input-media-area-channel-post/), [`inputMediaAreaVenue`](/reference/telegram/types/base/input-media-area-venue/), [`inputWalletCardSticker`](/reference/telegram/types/base/input-wallet-card-sticker/), [`mediaAreaChannelPost`](/reference/telegram/types/base/media-area-channel-post/), [`mediaAreaGeoPoint`](/reference/telegram/types/base/media-area-geo-point/), [`mediaAreaStarGift`](/reference/telegram/types/base/media-area-star-gift/), [`mediaAreaSuggestedReaction`](/reference/telegram/types/base/media-area-suggested-reaction/), [`mediaAreaUrl`](/reference/telegram/types/base/media-area-url/), [`mediaAreaVenue`](/reference/telegram/types/base/media-area-venue/), [`mediaAreaWeather`](/reference/telegram/types/base/media-area-weather/), [`wallet.cardSticker`](/reference/telegram/types/wallet/card-sticker/)

[Schema sources](/reference/telegram/#provenance)
