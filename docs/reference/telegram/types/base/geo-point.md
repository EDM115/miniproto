---
title: "geoPoint"
description: "Telegram type geoPoint returning GeoPoint."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "geoPoint"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0xb2a2f663"
---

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

[`GeoPoint`](/reference/telegram/types/results/geo-point/)

## Relationships

- Result family: [`GeoPoint`](/reference/telegram/types/results/geo-point/)
- Related constructors: [`geoPointEmpty`](/reference/telegram/types/base/geo-point-empty/)
- Accepted by: [`botInlineMessageMediaGeo`](/reference/telegram/types/base/bot-inline-message-media-geo/), [`botInlineMessageMediaVenue`](/reference/telegram/types/base/bot-inline-message-media-venue/), [`businessLocation`](/reference/telegram/types/base/business-location/), [`channelLocation`](/reference/telegram/types/base/channel-location/), [`mediaAreaGeoPoint`](/reference/telegram/types/base/media-area-geo-point/), [`mediaAreaVenue`](/reference/telegram/types/base/media-area-venue/), [`messageMediaGeo`](/reference/telegram/types/base/message-media-geo/), [`messageMediaGeoLive`](/reference/telegram/types/base/message-media-geo-live/), [`messageMediaVenue`](/reference/telegram/types/base/message-media-venue/), [`pageBlockMap`](/reference/telegram/types/base/page-block-map/), [`updateBotInlineQuery`](/reference/telegram/types/base/update-bot-inline-query/), [`updateBotInlineSend`](/reference/telegram/types/base/update-bot-inline-send/)

[Schema sources](/reference/telegram/#provenance)
