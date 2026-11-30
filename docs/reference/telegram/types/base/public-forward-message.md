---
title: "publicForwardMessage"
description: "Telegram type publicForwardMessage returning PublicForward."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "publicForwardMessage"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x01f2bf4a"
---

## Signature

```tl
publicForwardMessage#01f2bf4a message:Message = PublicForward;
```

## Result type

`PublicForward`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| message | Message | — | — |  |

## Python binding

```python
from miniproto.raw.types import PublicForwardMessage
```

Public access: `miniproto.raw.types.PublicForwardMessage`.

## Result family

[`PublicForward`](/reference/telegram/types/results/public-forward/)

## Relationships

- Result family: [`PublicForward`](/reference/telegram/types/results/public-forward/)
- Related constructors: [`publicForwardStory`](/reference/telegram/types/base/public-forward-story/)
- Accepted by: [`stats.publicForwards`](/reference/telegram/types/stats/public-forwards/)

[Schema sources](/reference/telegram/#provenance)
