---
title: "feed.interestCategory"
description: "Telegram type feed.interestCategory returning feed.InterestCategory."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "feed.interestCategory"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "feed"
layer: 238
schema_source: "tdlib"
constructor_id: "0x6c4666e3"
---

## Signature

```tl
feed.interestCategory#6c4666e3 flags:# id:int title:string emoji:flags.0?string emoji_document_id:flags.1?long = feed.InterestCategory;
```

## Result type

`feed.InterestCategory`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| id | int | — | — |  |
| title | string | — | — |  |
| emoji | flags.0?string | flags.0 | — |  |
| emoji_document_id | flags.1?long | flags.1 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| emoji | 0 | Controlled by `flags`; present when this bit is set. |
| emoji_document_id | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import FeedInterestCategory
```

Public access: `miniproto.raw.types.FeedInterestCategory`.

## Result family

[`feed.InterestCategory`](/reference/telegram/types/results/feed-interest-category/)

## Relationships

- Result family: [`feed.InterestCategory`](/reference/telegram/types/results/feed-interest-category/)
- Accepted by: [`feed.interestCategories`](/reference/telegram/types/feed/interest-categories/)

[Schema sources](/reference/telegram/#provenance)
