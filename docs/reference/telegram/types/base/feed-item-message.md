---
title: "feedItemMessage"
description: "Telegram type feedItemMessage returning FeedItem."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "feedItemMessage"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x7e73b3a5"
---

## Signature

```tl
feedItemMessage#7e73b3a5 message:Message = FeedItem;
```

## Result type

`FeedItem`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| message | Message | — | — |  |

## Python binding

```python
from miniproto.raw.types import FeedItemMessage
```

Public access: `miniproto.raw.types.FeedItemMessage`.

## Result family

[`FeedItem`](/reference/telegram/types/results/feed-item/)

## Relationships

- Result family: [`FeedItem`](/reference/telegram/types/results/feed-item/)
- Related constructors: [`feedItemInterestCategories`](/reference/telegram/types/base/feed-item-interest-categories/), [`feedItemMessageGroup`](/reference/telegram/types/base/feed-item-message-group/)
- Accepted by: [`feed.forYouFeed`](/reference/telegram/types/feed/for-you-feed/)

[Schema sources](/reference/telegram/#provenance)
