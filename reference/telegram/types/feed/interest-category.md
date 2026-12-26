# feed.interestCategory

Source: https://edm115.github.io/miniproto/reference/telegram/types/feed/interest-category/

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

[`feed.InterestCategory`](https://edm115.github.io/miniproto/reference/telegram/types/results/feed-interest-category.md)

## Relationships

- Result family: [`feed.InterestCategory`](https://edm115.github.io/miniproto/reference/telegram/types/results/feed-interest-category.md)
- Accepted by: [`feed.interestCategories`](https://edm115.github.io/miniproto/reference/telegram/types/feed/interest-categories.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
