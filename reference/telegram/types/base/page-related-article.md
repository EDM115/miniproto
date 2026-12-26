# pageRelatedArticle

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/page-related-article/

## Signature

```tl
pageRelatedArticle#b390dc08 flags:# url:string webpage_id:long title:flags.0?string description:flags.1?string photo_id:flags.2?long author:flags.3?string published_date:flags.4?int = PageRelatedArticle;
```

## Result type

`PageRelatedArticle`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| url | string | — | — |  |
| webpage_id | long | — | — |  |
| title | flags.0?string | flags.0 | — |  |
| description | flags.1?string | flags.1 | — |  |
| photo_id | flags.2?long | flags.2 | — |  |
| author | flags.3?string | flags.3 | — |  |
| published_date | flags.4?int | flags.4 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| title | 0 | Controlled by `flags`; present when this bit is set. |
| description | 1 | Controlled by `flags`; present when this bit is set. |
| photo_id | 2 | Controlled by `flags`; present when this bit is set. |
| author | 3 | Controlled by `flags`; present when this bit is set. |
| published_date | 4 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import PageRelatedArticle
```

Public access: `miniproto.raw.types.PageRelatedArticle`.

## Result family

[`PageRelatedArticle`](https://edm115.github.io/miniproto/reference/telegram/types/results/page-related-article.md)

## Relationships

- Result family: [`PageRelatedArticle`](https://edm115.github.io/miniproto/reference/telegram/types/results/page-related-article.md)
- Accepted by: [`pageBlockRelatedArticles`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-block-related-articles.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
