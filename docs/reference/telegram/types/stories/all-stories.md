---
title: "stories.allStories"
description: "Telegram type stories.allStories returning stories.AllStories."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "stories.allStories"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "stories"
layer: 238
schema_source: "tdlib"
constructor_id: "0x6efc5e81"
---

## Signature

```tl
stories.allStories#6efc5e81 flags:# has_more:flags.0?true count:int state:string peer_stories:Vector<PeerStories> chats:Vector<Chat> users:Vector<User> stealth_mode:StoriesStealthMode = stories.AllStories;
```

## Result type

`stories.AllStories`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| has_more | flags.0?true | flags.0 | — |  |
| count | int | — | — |  |
| state | string | — | — |  |
| peer_stories | Vector<PeerStories> | — | — |  |
| chats | Vector<Chat> | — | — |  |
| users | Vector<User> | — | — |  |
| stealth_mode | StoriesStealthMode | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| has_more | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import StoriesAllStories
```

Public access: `miniproto.raw.types.StoriesAllStories`.

## Result family

[`stories.AllStories`](/reference/telegram/types/results/stories-all-stories/)

## Relationships

- Result family: [`stories.AllStories`](/reference/telegram/types/results/stories-all-stories/)
- Related constructors: [`stories.allStoriesNotModified`](/reference/telegram/types/stories/all-stories-not-modified/)
- Returned by: [`stories.getAllStories()`](/reference/telegram/functions/stories/get-all-stories/)

[Schema sources](/reference/telegram/#provenance)
