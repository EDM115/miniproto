---
title: "publicForwardStory"
description: "Telegram type publicForwardStory returning PublicForward."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "publicForwardStory"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0xedf3add0"
---

## Signature

```tl
publicForwardStory#edf3add0 peer:Peer story:StoryItem = PublicForward;
```

## Result type

`PublicForward`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| peer | Peer | — | — |  |
| story | StoryItem | — | — |  |

## Python binding

```python
from miniproto.raw.types import PublicForwardStory
```

Public access: `miniproto.raw.types.PublicForwardStory`.

## Result family

[`PublicForward`](/reference/telegram/types/results/public-forward/)

## Relationships

- Result family: [`PublicForward`](/reference/telegram/types/results/public-forward/)
- Related constructors: [`publicForwardMessage`](/reference/telegram/types/base/public-forward-message/)
- Accepted by: [`stats.publicForwards`](/reference/telegram/types/stats/public-forwards/)

[Schema sources](/reference/telegram/#provenance)
