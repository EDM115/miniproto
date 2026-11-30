---
title: "pageListOrderedItemBlocks"
description: "Telegram type pageListOrderedItemBlocks returning PageListOrderedItem."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "pageListOrderedItemBlocks"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x8ff2d5f0"
---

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

[`PageListOrderedItem`](/reference/telegram/types/results/page-list-ordered-item/)

## Relationships

- Result family: [`PageListOrderedItem`](/reference/telegram/types/results/page-list-ordered-item/)
- Related constructors: [`pageListOrderedItemText`](/reference/telegram/types/base/page-list-ordered-item-text/)
- Accepted by: [`pageBlockOrderedList`](/reference/telegram/types/base/page-block-ordered-list/)

[Schema sources](/reference/telegram/#provenance)
