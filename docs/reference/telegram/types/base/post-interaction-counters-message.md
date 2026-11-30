---
title: "postInteractionCountersMessage"
description: "Telegram type postInteractionCountersMessage returning PostInteractionCounters."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "postInteractionCountersMessage"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0xe7058e7f"
---

## Signature

```tl
postInteractionCountersMessage#e7058e7f msg_id:int views:int forwards:int reactions:int = PostInteractionCounters;
```

## Result type

`PostInteractionCounters`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| msg_id | int | — | — |  |
| views | int | — | — |  |
| forwards | int | — | — |  |
| reactions | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import PostInteractionCountersMessage
```

Public access: `miniproto.raw.types.PostInteractionCountersMessage`.

## Result family

[`PostInteractionCounters`](/reference/telegram/types/results/post-interaction-counters/)

## Relationships

- Result family: [`PostInteractionCounters`](/reference/telegram/types/results/post-interaction-counters/)
- Related constructors: [`postInteractionCountersStory`](/reference/telegram/types/base/post-interaction-counters-story/)
- Accepted by: [`stats.broadcastStats`](/reference/telegram/types/stats/broadcast-stats/)

[Schema sources](/reference/telegram/#provenance)
