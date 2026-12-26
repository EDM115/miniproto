# channels.adminLogResults

Source: https://edm115.github.io/miniproto/reference/telegram/types/channels/admin-log-results/

## Signature

```tl
channels.adminLogResults#ed8af74d events:Vector<ChannelAdminLogEvent> chats:Vector<Chat> users:Vector<User> = channels.AdminLogResults;
```

## Result type

`channels.AdminLogResults`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| events | Vector<ChannelAdminLogEvent> | — | — |  |
| chats | Vector<Chat> | — | — |  |
| users | Vector<User> | — | — |  |

## Python binding

```python
from miniproto.raw.types import ChannelsAdminLogResults
```

Public access: `miniproto.raw.types.ChannelsAdminLogResults`.

## Result family

[`channels.AdminLogResults`](https://edm115.github.io/miniproto/reference/telegram/types/results/channels-admin-log-results.md)

## Relationships

- Result family: [`channels.AdminLogResults`](https://edm115.github.io/miniproto/reference/telegram/types/results/channels-admin-log-results.md)
- Returned by: [`channels.getAdminLog()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/get-admin-log.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
