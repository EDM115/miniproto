---
title: "stories.allStoriesNotModified"
description: "Telegram type stories.allStoriesNotModified returning stories.AllStories."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "stories.allStoriesNotModified"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "stories"
layer: 238
schema_source: "tdlib"
constructor_id: "0x1158fe3e"
---

## Signature

```tl
stories.allStoriesNotModified#1158fe3e flags:# state:string stealth_mode:StoriesStealthMode = stories.AllStories;
```

## Result type

`stories.AllStories`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| state | string | — | — |  |
| stealth_mode | StoriesStealthMode | — | — |  |

## Python binding

```python
from miniproto.raw.types import StoriesAllStoriesNotModified
```

Public access: `miniproto.raw.types.StoriesAllStoriesNotModified`.

## Result family

[`stories.AllStories`](/reference/telegram/types/results/stories-all-stories/)

## Relationships

- Result family: [`stories.AllStories`](/reference/telegram/types/results/stories-all-stories/)
- Related constructors: [`stories.allStories`](/reference/telegram/types/stories/all-stories/)
- Returned by: [`stories.getAllStories()`](/reference/telegram/functions/stories/get-all-stories/)

[Schema sources](/reference/telegram/#provenance)
