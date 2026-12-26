---
title: "channels.adminLogResults"
description: "Telegram type channels.adminLogResults returning channels.AdminLogResults."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "channels.adminLogResults"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "channels"
layer: 238
schema_source: "tdlib"
constructor_id: "0xed8af74d"
---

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

[`channels.AdminLogResults`](/reference/telegram/types/results/channels-admin-log-results/)

## Relationships

- Result family: [`channels.AdminLogResults`](/reference/telegram/types/results/channels-admin-log-results/)
- Returned by: [`channels.getAdminLog()`](/reference/telegram/functions/channels/get-admin-log/)

[Schema sources](/reference/telegram/#provenance)
