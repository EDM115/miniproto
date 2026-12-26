# channelAdminLogEvent

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/channel-admin-log-event/

## Signature

```tl
channelAdminLogEvent#1fad68cd id:long date:int user_id:long action:ChannelAdminLogEventAction = ChannelAdminLogEvent;
```

## Result type

`ChannelAdminLogEvent`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| id | long | — | — |  |
| date | int | — | — |  |
| user_id | long | — | — |  |
| action | ChannelAdminLogEventAction | — | — |  |

## Python binding

```python
from miniproto.raw.types import ChannelAdminLogEvent
```

Public access: `miniproto.raw.types.ChannelAdminLogEvent`.

## Result family

[`ChannelAdminLogEvent`](https://edm115.github.io/miniproto/reference/telegram/types/results/channel-admin-log-event.md)

## Relationships

- Result family: [`ChannelAdminLogEvent`](https://edm115.github.io/miniproto/reference/telegram/types/results/channel-admin-log-event.md)
- Accepted by: [`channels.adminLogResults`](https://edm115.github.io/miniproto/reference/telegram/types/channels/admin-log-results.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
