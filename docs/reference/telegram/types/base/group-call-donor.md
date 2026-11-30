---
title: "groupCallDonor"
description: "Telegram type groupCallDonor returning GroupCallDonor."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "groupCallDonor"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0xee430c85"
---

## Signature

```tl
groupCallDonor#ee430c85 flags:# top:flags.0?true my:flags.1?true peer_id:flags.3?Peer stars:long = GroupCallDonor;
```

## Result type

`GroupCallDonor`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| top | flags.0?true | flags.0 | — |  |
| my | flags.1?true | flags.1 | — |  |
| peer_id | flags.3?Peer | flags.3 | — |  |
| stars | long | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| top | 0 | Controlled by `flags`; present when this bit is set. |
| my | 1 | Controlled by `flags`; present when this bit is set. |
| peer_id | 3 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import GroupCallDonor
```

Public access: `miniproto.raw.types.GroupCallDonor`.

## Result family

[`GroupCallDonor`](/reference/telegram/types/results/group-call-donor/)

## Relationships

- Result family: [`GroupCallDonor`](/reference/telegram/types/results/group-call-donor/)
- Accepted by: [`phone.groupCallStars`](/reference/telegram/types/phone/group-call-stars/)

[Schema sources](/reference/telegram/#provenance)
