# pageTableCell

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/page-table-cell/

## Signature

```tl
pageTableCell#34566b6a flags:# header:flags.0?true align_center:flags.3?true align_right:flags.4?true valign_middle:flags.5?true valign_bottom:flags.6?true text:flags.7?RichText colspan:flags.1?int rowspan:flags.2?int = PageTableCell;
```

## Result type

`PageTableCell`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| header | flags.0?true | flags.0 | — |  |
| align_center | flags.3?true | flags.3 | — |  |
| align_right | flags.4?true | flags.4 | — |  |
| valign_middle | flags.5?true | flags.5 | — |  |
| valign_bottom | flags.6?true | flags.6 | — |  |
| text | flags.7?RichText | flags.7 | — |  |
| colspan | flags.1?int | flags.1 | — |  |
| rowspan | flags.2?int | flags.2 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| header | 0 | Controlled by `flags`; present when this bit is set. |
| align_center | 3 | Controlled by `flags`; present when this bit is set. |
| align_right | 4 | Controlled by `flags`; present when this bit is set. |
| valign_middle | 5 | Controlled by `flags`; present when this bit is set. |
| valign_bottom | 6 | Controlled by `flags`; present when this bit is set. |
| text | 7 | Controlled by `flags`; present when this bit is set. |
| colspan | 1 | Controlled by `flags`; present when this bit is set. |
| rowspan | 2 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import PageTableCell
```

Public access: `miniproto.raw.types.PageTableCell`.

## Result family

[`PageTableCell`](https://edm115.github.io/miniproto/reference/telegram/types/results/page-table-cell.md)

## Relationships

- Result family: [`PageTableCell`](https://edm115.github.io/miniproto/reference/telegram/types/results/page-table-cell.md)
- Accepted by: [`pageTableRow`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-table-row.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
