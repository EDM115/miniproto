---
title: "storyReactionPublicRepost"
description: "Telegram type storyReactionPublicRepost returning StoryReaction."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "storyReactionPublicRepost"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0xcfcd0f13"
---

## Signature

```tl
storyReactionPublicRepost#cfcd0f13 peer_id:Peer story:StoryItem = StoryReaction;
```

## Result type

`StoryReaction`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| peer_id | Peer | — | — |  |
| story | StoryItem | — | — |  |

## Python binding

```python
from miniproto.raw.types import StoryReactionPublicRepost
```

Public access: `miniproto.raw.types.StoryReactionPublicRepost`.

## Result family

[`StoryReaction`](/reference/telegram/types/results/story-reaction/)

## Relationships

- Result family: [`StoryReaction`](/reference/telegram/types/results/story-reaction/)
- Related constructors: [`storyReaction`](/reference/telegram/types/base/story-reaction/), [`storyReactionPublicForward`](/reference/telegram/types/base/story-reaction-public-forward/)
- Accepted by: [`stories.storyReactionsList`](/reference/telegram/types/stories/story-reactions-list/)

[Schema sources](/reference/telegram/#provenance)
