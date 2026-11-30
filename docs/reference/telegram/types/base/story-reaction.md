---
title: "storyReaction"
description: "Telegram type storyReaction returning StoryReaction."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "storyReaction"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x6090d6d5"
---

## Signature

```tl
storyReaction#6090d6d5 peer_id:Peer date:int reaction:Reaction = StoryReaction;
```

## Result type

`StoryReaction`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| peer_id | Peer | — | — |  |
| date | int | — | — |  |
| reaction | Reaction | — | — |  |

## Python binding

```python
from miniproto.raw.types import StoryReaction
```

Public access: `miniproto.raw.types.StoryReaction`.

## Result family

[`StoryReaction`](/reference/telegram/types/results/story-reaction/)

## Relationships

- Result family: [`StoryReaction`](/reference/telegram/types/results/story-reaction/)
- Related constructors: [`storyReactionPublicForward`](/reference/telegram/types/base/story-reaction-public-forward/), [`storyReactionPublicRepost`](/reference/telegram/types/base/story-reaction-public-repost/)
- Accepted by: [`stories.storyReactionsList`](/reference/telegram/types/stories/story-reactions-list/)

[Schema sources](/reference/telegram/#provenance)
