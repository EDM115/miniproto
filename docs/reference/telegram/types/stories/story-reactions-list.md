---
title: "stories.storyReactionsList"
description: "Telegram type stories.storyReactionsList returning stories.StoryReactionsList."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "stories.storyReactionsList"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "stories"
layer: 238
schema_source: "tdlib"
constructor_id: "0xaa5f789c"
---

## Signature

```tl
stories.storyReactionsList#aa5f789c flags:# count:int reactions:Vector<StoryReaction> chats:Vector<Chat> users:Vector<User> next_offset:flags.0?string = stories.StoryReactionsList;
```

## Result type

`stories.StoryReactionsList`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| count | int | — | — |  |
| reactions | Vector<StoryReaction> | — | — |  |
| chats | Vector<Chat> | — | — |  |
| users | Vector<User> | — | — |  |
| next_offset | flags.0?string | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| next_offset | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import StoriesStoryReactionsList
```

Public access: `miniproto.raw.types.StoriesStoryReactionsList`.

## Result family

[`stories.StoryReactionsList`](/reference/telegram/types/results/stories-story-reactions-list/)

## Relationships

- Result family: [`stories.StoryReactionsList`](/reference/telegram/types/results/stories-story-reactions-list/)
- Returned by: [`stories.getStoryReactionsList()`](/reference/telegram/functions/stories/get-story-reactions-list/)

[Schema sources](/reference/telegram/#provenance)
