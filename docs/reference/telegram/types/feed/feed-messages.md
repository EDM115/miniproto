---
title: "feed.feedMessages"
description: "Telegram type feed.feedMessages returning feed.FeedMessages."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "feed.feedMessages"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "feed"
layer: 238
schema_source: "tdlib"
constructor_id: "0xb5704d14"
---

## Signature

```tl
feed.feedMessages#b5704d14 flags:# settings:FeedSettings max_position:flags.0?FeedPosition min_position:flags.1?FeedPosition read_max_position:flags.2?FeedPosition messages:Vector<Message> chats:Vector<Chat> users:Vector<User> = feed.FeedMessages;
```

## Result type

`feed.FeedMessages`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| settings | FeedSettings | — | — |  |
| max_position | flags.0?FeedPosition | flags.0 | — |  |
| min_position | flags.1?FeedPosition | flags.1 | — |  |
| read_max_position | flags.2?FeedPosition | flags.2 | — |  |
| messages | Vector<Message> | — | — |  |
| chats | Vector<Chat> | — | — |  |
| users | Vector<User> | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| max_position | 0 | Controlled by `flags`; present when this bit is set. |
| min_position | 1 | Controlled by `flags`; present when this bit is set. |
| read_max_position | 2 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import FeedFeedMessages
```

Public access: `miniproto.raw.types.FeedFeedMessages`.

## Result family

[`feed.FeedMessages`](/reference/telegram/types/results/feed-feed-messages/)

## Relationships

- Result family: [`feed.FeedMessages`](/reference/telegram/types/results/feed-feed-messages/)
- Related constructors: [`feed.feedMessagesNotModified`](/reference/telegram/types/feed/feed-messages-not-modified/)
- Returned by: [`feed.getFeed()`](/reference/telegram/functions/feed/get-feed/)

[Schema sources](/reference/telegram/#provenance)
