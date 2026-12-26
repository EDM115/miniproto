---
title: "stories.stories"
description: "Telegram type stories.stories returning stories.Stories."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "stories.stories"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "stories"
layer: 238
schema_source: "tdlib"
constructor_id: "0x63c3dd0a"
---

## Signature

```tl
stories.stories#63c3dd0a flags:# count:int stories:Vector<StoryItem> pinned_to_top:flags.0?Vector<int> chats:Vector<Chat> users:Vector<User> = stories.Stories;
```

## Result type

`stories.Stories`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| count | int | — | — |  |
| stories | Vector<StoryItem> | — | — |  |
| pinned_to_top | flags.0?Vector<int> | flags.0 | — |  |
| chats | Vector<Chat> | — | — |  |
| users | Vector<User> | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| pinned_to_top | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import StoriesStories
```

Public access: `miniproto.raw.types.StoriesStories`.

## Result family

[`stories.Stories`](/reference/telegram/types/results/stories-stories/)

## Relationships

- Result family: [`stories.Stories`](/reference/telegram/types/results/stories-stories/)
- Returned by: [`stories.getAlbumStories()`](/reference/telegram/functions/stories/get-album-stories/), [`stories.getPinnedStories()`](/reference/telegram/functions/stories/get-pinned-stories/), [`stories.getStoriesArchive()`](/reference/telegram/functions/stories/get-stories-archive/), [`stories.getStoriesByID()`](/reference/telegram/functions/stories/get-stories-by-id/)

[Schema sources](/reference/telegram/#provenance)
