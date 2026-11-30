---
title: "foundStory"
description: "Telegram type foundStory returning FoundStory."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "foundStory"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0xe87acbc0"
---

## Signature

```tl
foundStory#e87acbc0 peer:Peer story:StoryItem = FoundStory;
```

## Result type

`FoundStory`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| peer | Peer | — | — |  |
| story | StoryItem | — | — |  |

## Python binding

```python
from miniproto.raw.types import FoundStory
```

Public access: `miniproto.raw.types.FoundStory`.

## Result family

[`FoundStory`](/reference/telegram/types/results/found-story/)

## Relationships

- Result family: [`FoundStory`](/reference/telegram/types/results/found-story/)
- Accepted by: [`stories.foundStories`](/reference/telegram/types/stories/found-stories/)

[Schema sources](/reference/telegram/#provenance)
