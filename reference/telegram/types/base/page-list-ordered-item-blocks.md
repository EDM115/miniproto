# pageListOrderedItemBlocks

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/page-list-ordered-item-blocks/

## Signature

```tl
pageListOrderedItemBlocks#8ff2d5f0 flags:# checkbox:flags.0?true checked:flags.1?true num:flags.2?string blocks:Vector<PageBlock> value:flags.3?int type:flags.4?string = PageListOrderedItem;
```

## Result type

`PageListOrderedItem`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| checkbox | flags.0?true | flags.0 | — |  |
| checked | flags.1?true | flags.1 | — |  |
| num | flags.2?string | flags.2 | — |  |
| blocks | Vector<PageBlock> | — | — |  |
| value | flags.3?int | flags.3 | — |  |
| type | flags.4?string | flags.4 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| checkbox | 0 | Controlled by `flags`; present when this bit is set. |
| checked | 1 | Controlled by `flags`; present when this bit is set. |
| num | 2 | Controlled by `flags`; present when this bit is set. |
| value | 3 | Controlled by `flags`; present when this bit is set. |
| type | 4 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import PageListOrderedItemBlocks
```

Public access: `miniproto.raw.types.PageListOrderedItemBlocks`.

## Result family

[`PageListOrderedItem`](https://edm115.github.io/miniproto/reference/telegram/types/results/page-list-ordered-item.md)

## Relationships

- Result family: [`PageListOrderedItem`](https://edm115.github.io/miniproto/reference/telegram/types/results/page-list-ordered-item.md)
- Related constructors: [`pageListOrderedItemText`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-list-ordered-item-text.md)
- Accepted by: [`pageBlockOrderedList`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-block-ordered-list.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
