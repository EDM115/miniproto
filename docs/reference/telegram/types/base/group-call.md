---
title: "groupCall"
description: "Telegram type groupCall returning GroupCall."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "groupCall"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0xefb2b617"
---

## Signature

```tl
groupCall#efb2b617 flags:# join_muted:flags.1?true can_change_join_muted:flags.2?true join_date_asc:flags.6?true schedule_start_subscribed:flags.8?true can_start_video:flags.9?true record_video_active:flags.11?true rtmp_stream:flags.12?true listeners_hidden:flags.13?true conference:flags.14?true creator:flags.15?true messages_enabled:flags.17?true can_change_messages_enabled:flags.18?true min:flags.19?true id:long access_hash:long participants_count:int title:flags.3?string stream_dc_id:flags.4?int record_start_date:flags.5?int schedule_date:flags.7?int unmuted_video_count:flags.10?int unmuted_video_limit:int version:int invite_link:flags.16?string send_paid_messages_stars:flags.20?long default_send_as:flags.21?Peer = GroupCall;
```

## Result type

`GroupCall`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| join_muted | flags.1?true | flags.1 | — |  |
| can_change_join_muted | flags.2?true | flags.2 | — |  |
| join_date_asc | flags.6?true | flags.6 | — |  |
| schedule_start_subscribed | flags.8?true | flags.8 | — |  |
| can_start_video | flags.9?true | flags.9 | — |  |
| record_video_active | flags.11?true | flags.11 | — |  |
| rtmp_stream | flags.12?true | flags.12 | — |  |
| listeners_hidden | flags.13?true | flags.13 | — |  |
| conference | flags.14?true | flags.14 | — |  |
| creator | flags.15?true | flags.15 | — |  |
| messages_enabled | flags.17?true | flags.17 | — |  |
| can_change_messages_enabled | flags.18?true | flags.18 | — |  |
| min | flags.19?true | flags.19 | — |  |
| id | long | — | — |  |
| access_hash | long | — | — |  |
| participants_count | int | — | — |  |
| title | flags.3?string | flags.3 | — |  |
| stream_dc_id | flags.4?int | flags.4 | — |  |
| record_start_date | flags.5?int | flags.5 | — |  |
| schedule_date | flags.7?int | flags.7 | — |  |
| unmuted_video_count | flags.10?int | flags.10 | — |  |
| unmuted_video_limit | int | — | — |  |
| version | int | — | — |  |
| invite_link | flags.16?string | flags.16 | — |  |
| send_paid_messages_stars | flags.20?long | flags.20 | — |  |
| default_send_as | flags.21?Peer | flags.21 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| join_muted | 1 | Controlled by `flags`; present when this bit is set. |
| can_change_join_muted | 2 | Controlled by `flags`; present when this bit is set. |
| join_date_asc | 6 | Controlled by `flags`; present when this bit is set. |
| schedule_start_subscribed | 8 | Controlled by `flags`; present when this bit is set. |
| can_start_video | 9 | Controlled by `flags`; present when this bit is set. |
| record_video_active | 11 | Controlled by `flags`; present when this bit is set. |
| rtmp_stream | 12 | Controlled by `flags`; present when this bit is set. |
| listeners_hidden | 13 | Controlled by `flags`; present when this bit is set. |
| conference | 14 | Controlled by `flags`; present when this bit is set. |
| creator | 15 | Controlled by `flags`; present when this bit is set. |
| messages_enabled | 17 | Controlled by `flags`; present when this bit is set. |
| can_change_messages_enabled | 18 | Controlled by `flags`; present when this bit is set. |
| min | 19 | Controlled by `flags`; present when this bit is set. |
| title | 3 | Controlled by `flags`; present when this bit is set. |
| stream_dc_id | 4 | Controlled by `flags`; present when this bit is set. |
| record_start_date | 5 | Controlled by `flags`; present when this bit is set. |
| schedule_date | 7 | Controlled by `flags`; present when this bit is set. |
| unmuted_video_count | 10 | Controlled by `flags`; present when this bit is set. |
| invite_link | 16 | Controlled by `flags`; present when this bit is set. |
| send_paid_messages_stars | 20 | Controlled by `flags`; present when this bit is set. |
| default_send_as | 21 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import GroupCall
```

Public access: `miniproto.raw.types.GroupCall`.

## Result family

[`GroupCall`](/reference/telegram/types/results/group-call/)

## Relationships

- Result family: [`GroupCall`](/reference/telegram/types/results/group-call/)
- Related constructors: [`groupCallDiscarded`](/reference/telegram/types/base/group-call-discarded/)
- Accepted by: [`phone.groupCall`](/reference/telegram/types/phone/group-call/), [`updateGroupCall`](/reference/telegram/types/base/update-group-call/)

[Schema sources](/reference/telegram/#provenance)
