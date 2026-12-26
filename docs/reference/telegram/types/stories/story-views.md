---
title: "stories.storyViews"
description: "Telegram type stories.storyViews returning stories.StoryViews."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "stories.storyViews"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "stories"
layer: 238
schema_source: "tdlib"
constructor_id: "0xde9eed1d"
---

## Signature

```tl
stories.storyViews#de9eed1d views:Vector<StoryViews> users:Vector<User> = stories.StoryViews;
```

## Result type

`stories.StoryViews`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| views | Vector<StoryViews> | — | — |  |
| users | Vector<User> | — | — |  |

## Python binding

```python
from miniproto.raw.types import StoriesStoryViews
```

Public access: `miniproto.raw.types.StoriesStoryViews`.

## Result family

[`stories.StoryViews`](/reference/telegram/types/results/stories-story-views/)

## Relationships

- Result family: [`stories.StoryViews`](/reference/telegram/types/results/stories-story-views/)
- Returned by: [`stories.getStoriesViews()`](/reference/telegram/functions/stories/get-stories-views/)

[Schema sources](/reference/telegram/#provenance)
