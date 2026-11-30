---
title: "groupCallDiscarded"
description: "Telegram type groupCallDiscarded returning GroupCall."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "groupCallDiscarded"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x7780bcb4"
---

## Signature

```tl
groupCallDiscarded#7780bcb4 id:long access_hash:long duration:int = GroupCall;
```

## Result type

`GroupCall`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| id | long | — | — |  |
| access_hash | long | — | — |  |
| duration | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import GroupCallDiscarded
```

Public access: `miniproto.raw.types.GroupCallDiscarded`.

## Result family

[`GroupCall`](/reference/telegram/types/results/group-call/)

## Relationships

- Result family: [`GroupCall`](/reference/telegram/types/results/group-call/)
- Related constructors: [`groupCall`](/reference/telegram/types/base/group-call/)
- Accepted by: [`phone.groupCall`](/reference/telegram/types/phone/group-call/), [`updateGroupCall`](/reference/telegram/types/base/update-group-call/)

[Schema sources](/reference/telegram/#provenance)
