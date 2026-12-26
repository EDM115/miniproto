---
title: "feed.getFeed"
description: "Telegram function feed.getFeed() returning feed.FeedMessages."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "feed.getFeed"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "feed"
layer: 238
schema_source: "tdlib"
constructor_id: "0x9be28f71"
---

## Signature

```tl
feed.getFeed#9be28f71 flags:# offset_to_max_read:flags.3?true filter_id:int settings:flags.4?FeedSourcesSettings offset_position:flags.0?FeedPosition add_offset:int limit:int max_position:flags.1?FeedPosition min_position:flags.2?FeedPosition hash:long = feed.FeedMessages;
```

## Result type

`feed.FeedMessages`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| offset_to_max_read | flags.3?true | flags.3 | — |  |
| filter_id | int | — | — |  |
| settings | flags.4?FeedSourcesSettings | flags.4 | — |  |
| offset_position | flags.0?FeedPosition | flags.0 | — |  |
| add_offset | int | — | — |  |
| limit | int | — | — |  |
| max_position | flags.1?FeedPosition | flags.1 | — |  |
| min_position | flags.2?FeedPosition | flags.2 | — |  |
| hash | long | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| offset_to_max_read | 3 | Controlled by `flags`; present when this bit is set. |
| settings | 4 | Controlled by `flags`; present when this bit is set. |
| offset_position | 0 | Controlled by `flags`; present when this bit is set. |
| max_position | 1 | Controlled by `flags`; present when this bit is set. |
| min_position | 2 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.functions import FeedGetFeed
```

Public access: `miniproto.raw.functions.FeedGetFeed`.

## Result family

[`feed.FeedMessages`](/reference/telegram/types/results/feed-feed-messages/)

## RPC errors

No RPC errors are mapped to this method by the pinned error database.

## Accepted types

[`FeedPosition`](/reference/telegram/types/results/feed-position/), [`FeedSourcesSettings`](/reference/telegram/types/results/feed-sources-settings/)
Known selected constructors: [`feedPosition`](/reference/telegram/types/base/feed-position/), [`feedSourcesSettings`](/reference/telegram/types/base/feed-sources-settings/)

## Returned types

[`feed.FeedMessages`](/reference/telegram/types/results/feed-feed-messages/)
Known selected constructors: [`feed.feedMessages`](/reference/telegram/types/feed/feed-messages/), [`feed.feedMessagesNotModified`](/reference/telegram/types/feed/feed-messages-not-modified/)

## Related methods

[`feed.readFeed()`](/reference/telegram/functions/feed/read-feed/)

[Schema sources](/reference/telegram/#provenance)
