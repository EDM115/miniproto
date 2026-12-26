---
title: "feedPosition"
description: "Telegram type feedPosition returning FeedPosition."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "feedPosition"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x5059dc73"
---

## Signature

```tl
feedPosition#5059dc73 date:int peer:Peer id:int = FeedPosition;
```

## Result type

`FeedPosition`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| date | int | — | — |  |
| peer | Peer | — | — |  |
| id | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import FeedPosition
```

Public access: `miniproto.raw.types.FeedPosition`.

## Result family

[`FeedPosition`](/reference/telegram/types/results/feed-position/)

## Relationships

- Result family: [`FeedPosition`](/reference/telegram/types/results/feed-position/)
- Accepted by: [`feed.getFeed()`](/reference/telegram/functions/feed/get-feed/), [`feed.readFeed()`](/reference/telegram/functions/feed/read-feed/), [`feed.feedMessages`](/reference/telegram/types/feed/feed-messages/), [`updateReadFeed`](/reference/telegram/types/base/update-read-feed/)

[Schema sources](/reference/telegram/#provenance)
