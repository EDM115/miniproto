---
title: "feed.getInterestCategories"
description: "Telegram function feed.getInterestCategories() returning feed.InterestCategories."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "feed.getInterestCategories"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "feed"
layer: 238
schema_source: "tdlib"
constructor_id: "0xba7a1dba"
---

## Signature

```tl
feed.getInterestCategories#ba7a1dba hash:long = feed.InterestCategories;
```

## Result type

`feed.InterestCategories`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| hash | long | — | — |  |

## Python binding

```python
from miniproto.raw.functions import FeedGetInterestCategories
```

Public access: `miniproto.raw.functions.FeedGetInterestCategories`.

## Result family

[`feed.InterestCategories`](/reference/telegram/types/results/feed-interest-categories/)

## RPC errors

No RPC errors are mapped to this method by the pinned error database.

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`feed.InterestCategories`](/reference/telegram/types/results/feed-interest-categories/)
Known selected constructors: [`feed.interestCategories`](/reference/telegram/types/feed/interest-categories/), [`feed.interestCategoriesNotModified`](/reference/telegram/types/feed/interest-categories-not-modified/)

[Schema sources](/reference/telegram/#provenance)
