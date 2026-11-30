---
title: "missingInvitee"
description: "Telegram type missingInvitee returning MissingInvitee."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "missingInvitee"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x628c9224"
---

## Signature

```tl
missingInvitee#628c9224 flags:# premium_would_allow_invite:flags.0?true premium_required_for_pm:flags.1?true user_id:long = MissingInvitee;
```

## Result type

`MissingInvitee`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| premium_would_allow_invite | flags.0?true | flags.0 | — |  |
| premium_required_for_pm | flags.1?true | flags.1 | — |  |
| user_id | long | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| premium_would_allow_invite | 0 | Controlled by `flags`; present when this bit is set. |
| premium_required_for_pm | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import MissingInvitee
```

Public access: `miniproto.raw.types.MissingInvitee`.

## Result family

[`MissingInvitee`](/reference/telegram/types/results/missing-invitee/)

## Relationships

- Result family: [`MissingInvitee`](/reference/telegram/types/results/missing-invitee/)
- Accepted by: [`messages.invitedUsers`](/reference/telegram/types/messages/invited-users/)

[Schema sources](/reference/telegram/#provenance)
