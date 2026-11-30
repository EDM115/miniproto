---
title: "groupCallMessage"
description: "Telegram type groupCallMessage returning GroupCallMessage."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "groupCallMessage"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x1a8afc7e"
---

## Signature

```tl
groupCallMessage#1a8afc7e flags:# from_admin:flags.1?true id:int from_id:Peer date:int message:TextWithEntities paid_message_stars:flags.0?long = GroupCallMessage;
```

## Result type

`GroupCallMessage`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| from_admin | flags.1?true | flags.1 | — |  |
| id | int | — | — |  |
| from_id | Peer | — | — |  |
| date | int | — | — |  |
| message | TextWithEntities | — | — |  |
| paid_message_stars | flags.0?long | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| from_admin | 1 | Controlled by `flags`; present when this bit is set. |
| paid_message_stars | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import GroupCallMessage
```

Public access: `miniproto.raw.types.GroupCallMessage`.

## Result family

[`GroupCallMessage`](/reference/telegram/types/results/group-call-message/)

## Relationships

- Result family: [`GroupCallMessage`](/reference/telegram/types/results/group-call-message/)
- Accepted by: [`updateGroupCallMessage`](/reference/telegram/types/base/update-group-call-message/)

[Schema sources](/reference/telegram/#provenance)
