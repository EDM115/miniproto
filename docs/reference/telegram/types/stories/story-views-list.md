---
title: "stories.storyViewsList"
description: "Telegram type stories.storyViewsList returning stories.StoryViewsList."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "stories.storyViewsList"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "stories"
layer: 238
schema_source: "tdlib"
constructor_id: "0x59d78fc5"
---

## Signature

```tl
stories.storyViewsList#59d78fc5 flags:# count:int views_count:int forwards_count:int reactions_count:int views:Vector<StoryView> chats:Vector<Chat> users:Vector<User> next_offset:flags.0?string = stories.StoryViewsList;
```

## Result type

`stories.StoryViewsList`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| count | int | — | — |  |
| views_count | int | — | — |  |
| forwards_count | int | — | — |  |
| reactions_count | int | — | — |  |
| views | Vector<StoryView> | — | — |  |
| chats | Vector<Chat> | — | — |  |
| users | Vector<User> | — | — |  |
| next_offset | flags.0?string | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| next_offset | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import StoriesStoryViewsList
```

Public access: `miniproto.raw.types.StoriesStoryViewsList`.

## Result family

[`stories.StoryViewsList`](/reference/telegram/types/results/stories-story-views-list/)

## Relationships

- Result family: [`stories.StoryViewsList`](/reference/telegram/types/results/stories-story-views-list/)
- Returned by: [`stories.getStoryViewsList()`](/reference/telegram/functions/stories/get-story-views-list/)

[Schema sources](/reference/telegram/#provenance)
