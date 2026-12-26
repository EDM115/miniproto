---
title: "feed.getForYou"
description: "Telegram function feed.getForYou() returning feed.ForYouFeed."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "feed.getForYou"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "feed"
layer: 238
schema_source: "tdlib"
constructor_id: "0x33b8e5eb"
---

## Signature

```tl
feed.getForYou#33b8e5eb flags:# refresh:flags.1?true query:flags.0?string limit:int = feed.ForYouFeed;
```

## Result type

`feed.ForYouFeed`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| refresh | flags.1?true | flags.1 | — |  |
| query | flags.0?string | flags.0 | — |  |
| limit | int | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| refresh | 1 | Controlled by `flags`; present when this bit is set. |
| query | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.functions import FeedGetForYou
```

Public access: `miniproto.raw.functions.FeedGetForYou`.

## Result family

[`feed.ForYouFeed`](/reference/telegram/types/results/feed-for-you-feed/)

## RPC errors

No RPC errors are mapped to this method by the pinned error database.

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`feed.ForYouFeed`](/reference/telegram/types/results/feed-for-you-feed/)
Known selected constructors: [`feed.forYouFeed`](/reference/telegram/types/feed/for-you-feed/)

[Schema sources](/reference/telegram/#provenance)
