---
title: "pageRelatedArticle"
description: "Telegram type pageRelatedArticle returning PageRelatedArticle."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "pageRelatedArticle"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0xb390dc08"
---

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

[`PageRelatedArticle`](/reference/telegram/types/results/page-related-article/)

## Relationships

- Result family: [`PageRelatedArticle`](/reference/telegram/types/results/page-related-article/)
- Accepted by: [`pageBlockRelatedArticles`](/reference/telegram/types/base/page-block-related-articles/)

[Schema sources](/reference/telegram/#provenance)
