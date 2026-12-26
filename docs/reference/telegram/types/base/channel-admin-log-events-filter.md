---
title: "channelAdminLogEventsFilter"
description: "Telegram type channelAdminLogEventsFilter returning ChannelAdminLogEventsFilter."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "channelAdminLogEventsFilter"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0xea107ae4"
---

## Signature

```tl
channelAdminLogEventsFilter#ea107ae4 flags:# join:flags.0?true leave:flags.1?true invite:flags.2?true ban:flags.3?true unban:flags.4?true kick:flags.5?true unkick:flags.6?true promote:flags.7?true demote:flags.8?true info:flags.9?true settings:flags.10?true pinned:flags.11?true edit:flags.12?true delete:flags.13?true group_call:flags.14?true invites:flags.15?true send:flags.16?true forums:flags.17?true sub_extend:flags.18?true edit_rank:flags.19?true = ChannelAdminLogEventsFilter;
```

## Result type

`ChannelAdminLogEventsFilter`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| join | flags.0?true | flags.0 | — |  |
| leave | flags.1?true | flags.1 | — |  |
| invite | flags.2?true | flags.2 | — |  |
| ban | flags.3?true | flags.3 | — |  |
| unban | flags.4?true | flags.4 | — |  |
| kick | flags.5?true | flags.5 | — |  |
| unkick | flags.6?true | flags.6 | — |  |
| promote | flags.7?true | flags.7 | — |  |
| demote | flags.8?true | flags.8 | — |  |
| info | flags.9?true | flags.9 | — |  |
| settings | flags.10?true | flags.10 | — |  |
| pinned | flags.11?true | flags.11 | — |  |
| edit | flags.12?true | flags.12 | — |  |
| delete | flags.13?true | flags.13 | — |  |
| group_call | flags.14?true | flags.14 | — |  |
| invites | flags.15?true | flags.15 | — |  |
| send | flags.16?true | flags.16 | — |  |
| forums | flags.17?true | flags.17 | — |  |
| sub_extend | flags.18?true | flags.18 | — |  |
| edit_rank | flags.19?true | flags.19 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| join | 0 | Controlled by `flags`; present when this bit is set. |
| leave | 1 | Controlled by `flags`; present when this bit is set. |
| invite | 2 | Controlled by `flags`; present when this bit is set. |
| ban | 3 | Controlled by `flags`; present when this bit is set. |
| unban | 4 | Controlled by `flags`; present when this bit is set. |
| kick | 5 | Controlled by `flags`; present when this bit is set. |
| unkick | 6 | Controlled by `flags`; present when this bit is set. |
| promote | 7 | Controlled by `flags`; present when this bit is set. |
| demote | 8 | Controlled by `flags`; present when this bit is set. |
| info | 9 | Controlled by `flags`; present when this bit is set. |
| settings | 10 | Controlled by `flags`; present when this bit is set. |
| pinned | 11 | Controlled by `flags`; present when this bit is set. |
| edit | 12 | Controlled by `flags`; present when this bit is set. |
| delete | 13 | Controlled by `flags`; present when this bit is set. |
| group_call | 14 | Controlled by `flags`; present when this bit is set. |
| invites | 15 | Controlled by `flags`; present when this bit is set. |
| send | 16 | Controlled by `flags`; present when this bit is set. |
| forums | 17 | Controlled by `flags`; present when this bit is set. |
| sub_extend | 18 | Controlled by `flags`; present when this bit is set. |
| edit_rank | 19 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import ChannelAdminLogEventsFilter
```

Public access: `miniproto.raw.types.ChannelAdminLogEventsFilter`.

## Result family

[`ChannelAdminLogEventsFilter`](/reference/telegram/types/results/channel-admin-log-events-filter/)

## Relationships

- Result family: [`ChannelAdminLogEventsFilter`](/reference/telegram/types/results/channel-admin-log-events-filter/)
- Accepted by: [`channels.getAdminLog()`](/reference/telegram/functions/channels/get-admin-log/)

[Schema sources](/reference/telegram/#provenance)
