# channelLocation

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/channel-location/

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

[`ChannelLocation`](https://edm115.github.io/miniproto/reference/telegram/types/results/channel-location.md)

## Relationships

- Result family: [`ChannelLocation`](https://edm115.github.io/miniproto/reference/telegram/types/results/channel-location.md)
- Related constructors: [`channelLocationEmpty`](https://edm115.github.io/miniproto/reference/telegram/types/base/channel-location-empty.md)
- Accepted by: [`channelAdminLogEventActionChangeLocation`](https://edm115.github.io/miniproto/reference/telegram/types/base/channel-admin-log-event-action-change-location.md), [`channelFull`](https://edm115.github.io/miniproto/reference/telegram/types/base/channel-full.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
