---
title: "storyReactionPublicForward"
description: "Telegram type storyReactionPublicForward returning StoryReaction."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "storyReactionPublicForward"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0xbbab2643"
---

## Signature

```tl
storyReactionPublicForward#bbab2643 message:Message = StoryReaction;
```

## Result type

`StoryReaction`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| message | Message | — | — |  |

## Python binding

```python
from miniproto.raw.types import StoryReactionPublicForward
```

Public access: `miniproto.raw.types.StoryReactionPublicForward`.

## Result family

[`StoryReaction`](/reference/telegram/types/results/story-reaction/)

## Relationships

- Result family: [`StoryReaction`](/reference/telegram/types/results/story-reaction/)
- Related constructors: [`storyReaction`](/reference/telegram/types/base/story-reaction/), [`storyReactionPublicRepost`](/reference/telegram/types/base/story-reaction-public-repost/)
- Accepted by: [`stories.storyReactionsList`](/reference/telegram/types/stories/story-reactions-list/)

[Schema sources](/reference/telegram/#provenance)
