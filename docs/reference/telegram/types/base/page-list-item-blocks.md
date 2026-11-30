---
title: "pageListItemBlocks"
description: "Telegram type pageListItemBlocks returning PageListItem."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "pageListItemBlocks"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x63ca67aa"
---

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

[`PageListItem`](/reference/telegram/types/results/page-list-item/)

## Relationships

- Result family: [`PageListItem`](/reference/telegram/types/results/page-list-item/)
- Related constructors: [`pageListItemText`](/reference/telegram/types/base/page-list-item-text/)
- Accepted by: [`pageBlockList`](/reference/telegram/types/base/page-block-list/)

[Schema sources](/reference/telegram/#provenance)
