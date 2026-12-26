---
title: "feedItemMessageGroup"
description: "Telegram type feedItemMessageGroup returning FeedItem."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "feedItemMessageGroup"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x652f4c71"
---

## Signature

```tl
feedItemMessageGroup#652f4c71 messages:Vector<Message> = FeedItem;
```

## Result type

`FeedItem`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| messages | Vector<Message> | — | — |  |

## Python binding

```python
from miniproto.raw.types import FeedItemMessageGroup
```

Public access: `miniproto.raw.types.FeedItemMessageGroup`.

## Result family

[`FeedItem`](/reference/telegram/types/results/feed-item/)

## Relationships

- Result family: [`FeedItem`](/reference/telegram/types/results/feed-item/)
- Related constructors: [`feedItemInterestCategories`](/reference/telegram/types/base/feed-item-interest-categories/), [`feedItemMessage`](/reference/telegram/types/base/feed-item-message/)
- Accepted by: [`feed.forYouFeed`](/reference/telegram/types/feed/for-you-feed/)

[Schema sources](/reference/telegram/#provenance)
