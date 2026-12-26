---
title: "stories.foundStories"
description: "Telegram type stories.foundStories returning stories.FoundStories."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "stories.foundStories"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "stories"
layer: 238
schema_source: "tdlib"
constructor_id: "0xe2de7737"
---

## Signature

```tl
stories.foundStories#e2de7737 flags:# count:int stories:Vector<FoundStory> next_offset:flags.0?string chats:Vector<Chat> users:Vector<User> = stories.FoundStories;
```

## Result type

`stories.FoundStories`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| count | int | — | — |  |
| stories | Vector<FoundStory> | — | — |  |
| next_offset | flags.0?string | flags.0 | — |  |
| chats | Vector<Chat> | — | — |  |
| users | Vector<User> | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| next_offset | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import StoriesFoundStories
```

Public access: `miniproto.raw.types.StoriesFoundStories`.

## Result family

[`stories.FoundStories`](/reference/telegram/types/results/stories-found-stories/)

## Relationships

- Result family: [`stories.FoundStories`](/reference/telegram/types/results/stories-found-stories/)
- Returned by: [`stories.searchPosts()`](/reference/telegram/functions/stories/search-posts/)

[Schema sources](/reference/telegram/#provenance)
