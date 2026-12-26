---
title: "feed.feedMessagesNotModified"
description: "Telegram type feed.feedMessagesNotModified returning feed.FeedMessages."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "feed.feedMessagesNotModified"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "feed"
layer: 238
schema_source: "tdlib"
constructor_id: "0xc7a196e2"
---

## Signature

```tl
feed.feedMessagesNotModified#c7a196e2 settings:FeedSettings = feed.FeedMessages;
```

## Result type

`feed.FeedMessages`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| settings | FeedSettings | — | — |  |

## Python binding

```python
from miniproto.raw.types import FeedFeedMessagesNotModified
```

Public access: `miniproto.raw.types.FeedFeedMessagesNotModified`.

## Result family

[`feed.FeedMessages`](/reference/telegram/types/results/feed-feed-messages/)

## Relationships

- Result family: [`feed.FeedMessages`](/reference/telegram/types/results/feed-feed-messages/)
- Related constructors: [`feed.feedMessages`](/reference/telegram/types/feed/feed-messages/)
- Returned by: [`feed.getFeed()`](/reference/telegram/functions/feed/get-feed/)

[Schema sources](/reference/telegram/#provenance)
