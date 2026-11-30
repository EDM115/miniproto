---
title: "storyView"
description: "Telegram type storyView returning StoryView."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "storyView"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0xb0bdeac5"
---

## Signature

```tl
storyView#b0bdeac5 flags:# blocked:flags.0?true blocked_my_stories_from:flags.1?true user_id:long date:int reaction:flags.2?Reaction = StoryView;
```

## Result type

`StoryView`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| blocked | flags.0?true | flags.0 | — |  |
| blocked_my_stories_from | flags.1?true | flags.1 | — |  |
| user_id | long | — | — |  |
| date | int | — | — |  |
| reaction | flags.2?Reaction | flags.2 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| blocked | 0 | Controlled by `flags`; present when this bit is set. |
| blocked_my_stories_from | 1 | Controlled by `flags`; present when this bit is set. |
| reaction | 2 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import StoryView
```

Public access: `miniproto.raw.types.StoryView`.

## Result family

[`StoryView`](/reference/telegram/types/results/story-view/)

## Relationships

- Result family: [`StoryView`](/reference/telegram/types/results/story-view/)
- Related constructors: [`storyViewPublicForward`](/reference/telegram/types/base/story-view-public-forward/), [`storyViewPublicRepost`](/reference/telegram/types/base/story-view-public-repost/)
- Accepted by: [`stories.storyViewsList`](/reference/telegram/types/stories/story-views-list/)

[Schema sources](/reference/telegram/#provenance)
