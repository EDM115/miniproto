# pageListItemBlocks

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/page-list-item-blocks/

## Signature

```tl
pageListItemBlocks#63ca67aa flags:# checkbox:flags.0?true checked:flags.1?true blocks:Vector<PageBlock> = PageListItem;
```

## Result type

`PageListItem`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| checkbox | flags.0?true | flags.0 | — |  |
| checked | flags.1?true | flags.1 | — |  |
| blocks | Vector<PageBlock> | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| checkbox | 0 | Controlled by `flags`; present when this bit is set. |
| checked | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import PageListItemBlocks
```

Public access: `miniproto.raw.types.PageListItemBlocks`.

## Result family

[`PageListItem`](https://edm115.github.io/miniproto/reference/telegram/types/results/page-list-item.md)

## Relationships

- Result family: [`PageListItem`](https://edm115.github.io/miniproto/reference/telegram/types/results/page-list-item.md)
- Related constructors: [`pageListItemText`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-list-item-text.md)
- Accepted by: [`pageBlockList`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-block-list.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
