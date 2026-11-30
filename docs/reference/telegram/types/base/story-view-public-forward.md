---
title: "storyViewPublicForward"
description: "Telegram type storyViewPublicForward returning StoryView."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "storyViewPublicForward"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x9083670b"
---

## Signature

```tl
storyViewPublicForward#9083670b flags:# blocked:flags.0?true blocked_my_stories_from:flags.1?true message:Message = StoryView;
```

## Result type

`StoryView`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| blocked | flags.0?true | flags.0 | — |  |
| blocked_my_stories_from | flags.1?true | flags.1 | — |  |
| message | Message | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| blocked | 0 | Controlled by `flags`; present when this bit is set. |
| blocked_my_stories_from | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import StoryViewPublicForward
```

Public access: `miniproto.raw.types.StoryViewPublicForward`.

## Result family

[`StoryView`](/reference/telegram/types/results/story-view/)

## Relationships

- Result family: [`StoryView`](/reference/telegram/types/results/story-view/)
- Related constructors: [`storyView`](/reference/telegram/types/base/story-view/), [`storyViewPublicRepost`](/reference/telegram/types/base/story-view-public-repost/)
- Accepted by: [`stories.storyViewsList`](/reference/telegram/types/stories/story-views-list/)

[Schema sources](/reference/telegram/#provenance)
