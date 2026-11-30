---
title: "postInteractionCountersStory"
description: "Telegram type postInteractionCountersStory returning PostInteractionCounters."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "postInteractionCountersStory"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x8a480e27"
---

## Signature

```tl
postInteractionCountersStory#8a480e27 story_id:int views:int forwards:int reactions:int = PostInteractionCounters;
```

## Result type

`PostInteractionCounters`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| story_id | int | — | — |  |
| views | int | — | — |  |
| forwards | int | — | — |  |
| reactions | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import PostInteractionCountersStory
```

Public access: `miniproto.raw.types.PostInteractionCountersStory`.

## Result family

[`PostInteractionCounters`](/reference/telegram/types/results/post-interaction-counters/)

## Relationships

- Result family: [`PostInteractionCounters`](/reference/telegram/types/results/post-interaction-counters/)
- Related constructors: [`postInteractionCountersMessage`](/reference/telegram/types/base/post-interaction-counters-message/)
- Accepted by: [`stats.broadcastStats`](/reference/telegram/types/stats/broadcast-stats/)

[Schema sources](/reference/telegram/#provenance)
