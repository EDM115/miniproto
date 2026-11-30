---
title: "channelAdminLogEvent"
description: "Telegram type channelAdminLogEvent returning ChannelAdminLogEvent."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "channelAdminLogEvent"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x1fad68cd"
---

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

[`ChannelAdminLogEvent`](/reference/telegram/types/results/channel-admin-log-event/)

## Relationships

- Result family: [`ChannelAdminLogEvent`](/reference/telegram/types/results/channel-admin-log-event/)
- Accepted by: [`channels.adminLogResults`](/reference/telegram/types/channels/admin-log-results/)

[Schema sources](/reference/telegram/#provenance)
