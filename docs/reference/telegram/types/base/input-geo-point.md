---
title: "inputGeoPoint"
description: "Telegram type inputGeoPoint returning InputGeoPoint."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "inputGeoPoint"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x48222faf"
---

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

[`InputGeoPoint`](/reference/telegram/types/results/input-geo-point/)

## Relationships

- Result family: [`InputGeoPoint`](/reference/telegram/types/results/input-geo-point/)
- Related constructors: [`inputGeoPointEmpty`](/reference/telegram/types/base/input-geo-point-empty/)
- Accepted by: [`account.updateBusinessLocation()`](/reference/telegram/functions/account/update-business-location/), [`channels.createChannel()`](/reference/telegram/functions/channels/create-channel/), [`channels.editLocation()`](/reference/telegram/functions/channels/edit-location/), [`contacts.getLocated()`](/reference/telegram/functions/contacts/get-located/), [`messages.getInlineBotResults()`](/reference/telegram/functions/messages/get-inline-bot-results/), [`inputBotInlineMessageMediaGeo`](/reference/telegram/types/base/input-bot-inline-message-media-geo/), [`inputBotInlineMessageMediaVenue`](/reference/telegram/types/base/input-bot-inline-message-media-venue/), [`inputMediaGeoLive`](/reference/telegram/types/base/input-media-geo-live/), [`inputMediaGeoPoint`](/reference/telegram/types/base/input-media-geo-point/), [`inputMediaVenue`](/reference/telegram/types/base/input-media-venue/), [`inputPageBlockMap`](/reference/telegram/types/base/input-page-block-map/), [`inputWebFileGeoPointLocation`](/reference/telegram/types/base/input-web-file-geo-point-location/)

[Schema sources](/reference/telegram/#provenance)
