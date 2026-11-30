---
title: "pageListItemText"
description: "Telegram type pageListItemText returning PageListItem."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "pageListItemText"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x2f58683c"
---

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

[`PageListItem`](/reference/telegram/types/results/page-list-item/)

## Relationships

- Result family: [`PageListItem`](/reference/telegram/types/results/page-list-item/)
- Related constructors: [`pageListItemBlocks`](/reference/telegram/types/base/page-list-item-blocks/)
- Accepted by: [`pageBlockList`](/reference/telegram/types/base/page-block-list/)

[Schema sources](/reference/telegram/#provenance)
