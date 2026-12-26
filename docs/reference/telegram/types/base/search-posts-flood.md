---
title: "searchPostsFlood"
description: "Telegram type searchPostsFlood returning SearchPostsFlood."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "searchPostsFlood"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x3e0b5b6a"
---

## Signature

```tl
searchPostsFlood#3e0b5b6a flags:# query_is_free:flags.0?true total_daily:int remains:int wait_till:flags.1?int stars_amount:long = SearchPostsFlood;
```

## Result type

`SearchPostsFlood`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| query_is_free | flags.0?true | flags.0 | — |  |
| total_daily | int | — | — |  |
| remains | int | — | — |  |
| wait_till | flags.1?int | flags.1 | — |  |
| stars_amount | long | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| query_is_free | 0 | Controlled by `flags`; present when this bit is set. |
| wait_till | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import SearchPostsFlood
```

Public access: `miniproto.raw.types.SearchPostsFlood`.

## Result family

[`SearchPostsFlood`](/reference/telegram/types/results/search-posts-flood/)

## Relationships

- Result family: [`SearchPostsFlood`](/reference/telegram/types/results/search-posts-flood/)
- Accepted by: [`messages.messagesSlice`](/reference/telegram/types/messages/messages-slice/)
- Returned by: [`channels.checkSearchPostsFlood()`](/reference/telegram/functions/channels/check-search-posts-flood/)

[Schema sources](/reference/telegram/#provenance)
