---
title: "storyViews"
description: "Telegram type storyViews returning StoryViews."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "storyViews"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x8d595cd6"
---

## Signature

```tl
storyViews#8d595cd6 flags:# has_viewers:flags.1?true views_count:int forwards_count:flags.2?int reactions:flags.3?Vector<ReactionCount> reactions_count:flags.4?int recent_viewers:flags.0?Vector<long> = StoryViews;
```

## Result type

`StoryViews`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| has_viewers | flags.1?true | flags.1 | — |  |
| views_count | int | — | — |  |
| forwards_count | flags.2?int | flags.2 | — |  |
| reactions | flags.3?Vector<ReactionCount> | flags.3 | — |  |
| reactions_count | flags.4?int | flags.4 | — |  |
| recent_viewers | flags.0?Vector<long> | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| has_viewers | 1 | Controlled by `flags`; present when this bit is set. |
| forwards_count | 2 | Controlled by `flags`; present when this bit is set. |
| reactions | 3 | Controlled by `flags`; present when this bit is set. |
| reactions_count | 4 | Controlled by `flags`; present when this bit is set. |
| recent_viewers | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import StoryViews
```

Public access: `miniproto.raw.types.StoryViews`.

## Result family

[`StoryViews`](/reference/telegram/types/results/story-views/)

## Relationships

- Result family: [`StoryViews`](/reference/telegram/types/results/story-views/)
- Accepted by: [`stories.storyViews`](/reference/telegram/types/stories/story-views/), [`storyItem`](/reference/telegram/types/base/story-item/)

[Schema sources](/reference/telegram/#provenance)
