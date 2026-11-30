---
title: "storyItemSkipped"
description: "Telegram type storyItemSkipped returning StoryItem."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "storyItemSkipped"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0xffadc913"
---

## Signature

```tl
storyItemSkipped#ffadc913 flags:# close_friends:flags.8?true live:flags.9?true id:int date:int expire_date:int = StoryItem;
```

## Result type

`StoryItem`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| close_friends | flags.8?true | flags.8 | — |  |
| live | flags.9?true | flags.9 | — |  |
| id | int | — | — |  |
| date | int | — | — |  |
| expire_date | int | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| close_friends | 8 | Controlled by `flags`; present when this bit is set. |
| live | 9 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import StoryItemSkipped
```

Public access: `miniproto.raw.types.StoryItemSkipped`.

## Result family

[`StoryItem`](/reference/telegram/types/results/story-item/)

## Relationships

- Result family: [`StoryItem`](/reference/telegram/types/results/story-item/)
- Related constructors: [`storyItem`](/reference/telegram/types/base/story-item/), [`storyItemDeleted`](/reference/telegram/types/base/story-item-deleted/)
- Accepted by: [`foundStory`](/reference/telegram/types/base/found-story/), [`messageMediaStory`](/reference/telegram/types/base/message-media-story/), [`peerStories`](/reference/telegram/types/base/peer-stories/), [`publicForwardStory`](/reference/telegram/types/base/public-forward-story/), [`stories.stories`](/reference/telegram/types/stories/stories/), [`storyReactionPublicRepost`](/reference/telegram/types/base/story-reaction-public-repost/), [`storyViewPublicRepost`](/reference/telegram/types/base/story-view-public-repost/), [`updateStory`](/reference/telegram/types/base/update-story/), [`webPageAttributeStory`](/reference/telegram/types/base/web-page-attribute-story/)

[Schema sources](/reference/telegram/#provenance)
