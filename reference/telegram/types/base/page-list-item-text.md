# pageListItemText

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/page-list-item-text/

## Signature

```tl
pageListItemText#2f58683c flags:# checkbox:flags.0?true checked:flags.1?true text:RichText = PageListItem;
```

## Result type

`PageListItem`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| checkbox | flags.0?true | flags.0 | — |  |
| checked | flags.1?true | flags.1 | — |  |
| text | RichText | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| checkbox | 0 | Controlled by `flags`; present when this bit is set. |
| checked | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import PageListItemText
```

Public access: `miniproto.raw.types.PageListItemText`.

## Result family

[`PageListItem`](https://edm115.github.io/miniproto/reference/telegram/types/results/page-list-item.md)

## Relationships

- Result family: [`PageListItem`](https://edm115.github.io/miniproto/reference/telegram/types/results/page-list-item.md)
- Related constructors: [`pageListItemBlocks`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-list-item-blocks.md)
- Accepted by: [`pageBlockList`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-block-list.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
