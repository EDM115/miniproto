# feed.interestCategories

Source: https://edm115.github.io/miniproto/reference/telegram/types/feed/interest-categories/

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

[`feed.InterestCategories`](https://edm115.github.io/miniproto/reference/telegram/types/results/feed-interest-categories.md)

## Relationships

- Result family: [`feed.InterestCategories`](https://edm115.github.io/miniproto/reference/telegram/types/results/feed-interest-categories.md)
- Related constructors: [`feed.interestCategoriesNotModified`](https://edm115.github.io/miniproto/reference/telegram/types/feed/interest-categories-not-modified.md)
- Returned by: [`feed.getInterestCategories()`](https://edm115.github.io/miniproto/reference/telegram/functions/feed/get-interest-categories.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
