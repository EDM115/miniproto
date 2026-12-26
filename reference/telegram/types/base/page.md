# page

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/page/

## Signature

```tl
page#98657f0d flags:# part:flags.0?true rtl:flags.1?true v2:flags.2?true url:string blocks:Vector<PageBlock> photos:Vector<Photo> documents:Vector<Document> views:flags.3?int = Page;
```

## Result type

`Page`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| part | flags.0?true | flags.0 | — |  |
| rtl | flags.1?true | flags.1 | — |  |
| v2 | flags.2?true | flags.2 | — |  |
| url | string | — | — |  |
| blocks | Vector<PageBlock> | — | — |  |
| photos | Vector<Photo> | — | — |  |
| documents | Vector<Document> | — | — |  |
| views | flags.3?int | flags.3 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| part | 0 | Controlled by `flags`; present when this bit is set. |
| rtl | 1 | Controlled by `flags`; present when this bit is set. |
| v2 | 2 | Controlled by `flags`; present when this bit is set. |
| views | 3 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import Page
```

Public access: `miniproto.raw.types.Page`.

## Result family

[`Page`](https://edm115.github.io/miniproto/reference/telegram/types/results/page.md)

## Relationships

- Result family: [`Page`](https://edm115.github.io/miniproto/reference/telegram/types/results/page.md)
- Accepted by: [`webPage`](https://edm115.github.io/miniproto/reference/telegram/types/base/web-page.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
