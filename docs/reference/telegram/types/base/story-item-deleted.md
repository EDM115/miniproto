---
title: "storyItemDeleted"
description: "Telegram type storyItemDeleted returning StoryItem."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "storyItemDeleted"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x51e6ee4f"
---

## Signature

```tl
storyItemDeleted#51e6ee4f id:int = StoryItem;
```

## Result type

`StoryItem`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| id | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import StoryItemDeleted
```

Public access: `miniproto.raw.types.StoryItemDeleted`.

## Result family

[`StoryItem`](/reference/telegram/types/results/story-item/)

## Relationships

- Result family: [`StoryItem`](/reference/telegram/types/results/story-item/)
- Related constructors: [`storyItem`](/reference/telegram/types/base/story-item/), [`storyItemSkipped`](/reference/telegram/types/base/story-item-skipped/)
- Accepted by: [`foundStory`](/reference/telegram/types/base/found-story/), [`messageMediaStory`](/reference/telegram/types/base/message-media-story/), [`peerStories`](/reference/telegram/types/base/peer-stories/), [`publicForwardStory`](/reference/telegram/types/base/public-forward-story/), [`stories.stories`](/reference/telegram/types/stories/stories/), [`storyReactionPublicRepost`](/reference/telegram/types/base/story-reaction-public-repost/), [`storyViewPublicRepost`](/reference/telegram/types/base/story-view-public-repost/), [`updateStory`](/reference/telegram/types/base/update-story/), [`webPageAttributeStory`](/reference/telegram/types/base/web-page-attribute-story/)

[Schema sources](/reference/telegram/#provenance)
