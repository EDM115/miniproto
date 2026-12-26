---
title: "feed.interestCategories"
description: "Telegram type feed.interestCategories returning feed.InterestCategories."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "feed.interestCategories"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "feed"
layer: 238
schema_source: "tdlib"
constructor_id: "0xecb62fa0"
---

## Signature

```tl
feed.interestCategories#ecb62fa0 categories:Vector<feed.InterestCategory> selected:Vector<int> = feed.InterestCategories;
```

## Result type

`feed.InterestCategories`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| categories | Vector<feed.InterestCategory> | — | — |  |
| selected | Vector<int> | — | — |  |

## Python binding

```python
from miniproto.raw.types import FeedInterestCategories
```

Public access: `miniproto.raw.types.FeedInterestCategories`.

## Result family

[`feed.InterestCategories`](/reference/telegram/types/results/feed-interest-categories/)

## Relationships

- Result family: [`feed.InterestCategories`](/reference/telegram/types/results/feed-interest-categories/)
- Related constructors: [`feed.interestCategoriesNotModified`](/reference/telegram/types/feed/interest-categories-not-modified/)
- Returned by: [`feed.getInterestCategories()`](/reference/telegram/functions/feed/get-interest-categories/)

[Schema sources](/reference/telegram/#provenance)
