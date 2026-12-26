---
title: "stories.canSendStoryCount"
description: "Telegram type stories.canSendStoryCount returning stories.CanSendStoryCount."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "stories.canSendStoryCount"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "stories"
layer: 238
schema_source: "tdlib"
constructor_id: "0xc387c04e"
---

## Signature

```tl
stories.canSendStoryCount#c387c04e count_remains:int = stories.CanSendStoryCount;
```

## Result type

`stories.CanSendStoryCount`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| count_remains | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import StoriesCanSendStoryCount
```

Public access: `miniproto.raw.types.StoriesCanSendStoryCount`.

## Result family

[`stories.CanSendStoryCount`](/reference/telegram/types/results/stories-can-send-story-count/)

## Relationships

- Result family: [`stories.CanSendStoryCount`](/reference/telegram/types/results/stories-can-send-story-count/)
- Returned by: [`stories.canSendStory()`](/reference/telegram/functions/stories/can-send-story/)

[Schema sources](/reference/telegram/#provenance)
