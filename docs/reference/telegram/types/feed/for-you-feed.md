---
title: "feed.forYouFeed"
description: "Telegram type feed.forYouFeed returning feed.ForYouFeed."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "feed.forYouFeed"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "feed"
layer: 238
schema_source: "tdlib"
constructor_id: "0xbea16ebd"
---

## Signature

```tl
feed.forYouFeed#bea16ebd flags:# items:Vector<FeedItem> chats:Vector<Chat> users:Vector<User> recommendation_id:flags.0?long = feed.ForYouFeed;
```

## Result type

`feed.ForYouFeed`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| items | Vector<FeedItem> | — | — |  |
| chats | Vector<Chat> | — | — |  |
| users | Vector<User> | — | — |  |
| recommendation_id | flags.0?long | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| recommendation_id | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import FeedForYouFeed
```

Public access: `miniproto.raw.types.FeedForYouFeed`.

## Result family

[`feed.ForYouFeed`](/reference/telegram/types/results/feed-for-you-feed/)

## Relationships

- Result family: [`feed.ForYouFeed`](/reference/telegram/types/results/feed-for-you-feed/)
- Returned by: [`feed.getForYou()`](/reference/telegram/functions/feed/get-for-you/)

[Schema sources](/reference/telegram/#provenance)
