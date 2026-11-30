---
title: "restrictionReason"
description: "Telegram type restrictionReason returning RestrictionReason."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "restrictionReason"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0xd072acb4"
---

## Signature

```tl
restrictionReason#d072acb4 platform:string reason:string text:string = RestrictionReason;
```

## Result type

`RestrictionReason`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| platform | string | — | — |  |
| reason | string | — | — |  |
| text | string | — | — |  |

## Python binding

```python
from miniproto.raw.types import RestrictionReason
```

Public access: `miniproto.raw.types.RestrictionReason`.

## Result family

[`RestrictionReason`](/reference/telegram/types/results/restriction-reason/)

## Relationships

- Result family: [`RestrictionReason`](/reference/telegram/types/results/restriction-reason/)
- Accepted by: [`channel`](/reference/telegram/types/base/channel/), [`message`](/reference/telegram/types/base/message/), [`user`](/reference/telegram/types/base/user/)

[Schema sources](/reference/telegram/#provenance)
