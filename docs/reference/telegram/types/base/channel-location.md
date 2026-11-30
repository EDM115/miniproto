---
title: "channelLocation"
description: "Telegram type channelLocation returning ChannelLocation."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "channelLocation"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x209b82db"
---

## Signature

```tl
channelLocation#209b82db geo_point:GeoPoint address:string = ChannelLocation;
```

## Result type

`ChannelLocation`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| geo_point | GeoPoint | — | — |  |
| address | string | — | — |  |

## Python binding

```python
from miniproto.raw.types import ChannelLocation
```

Public access: `miniproto.raw.types.ChannelLocation`.

## Result family

[`ChannelLocation`](/reference/telegram/types/results/channel-location/)

## Relationships

- Result family: [`ChannelLocation`](/reference/telegram/types/results/channel-location/)
- Related constructors: [`channelLocationEmpty`](/reference/telegram/types/base/channel-location-empty/)
- Accepted by: [`channelAdminLogEventActionChangeLocation`](/reference/telegram/types/base/channel-admin-log-event-action-change-location/), [`channelFull`](/reference/telegram/types/base/channel-full/)

[Schema sources](/reference/telegram/#provenance)
