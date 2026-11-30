---
title: "pageButton"
description: "Telegram type pageButton returning PageButton."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "pageButton"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x692a5488"
---

## Signature

```tl
pageButton#692a5488 flags:# text:RichText type:InlineButtonType style:flags.0?RichButtonStyle = PageButton;
```

## Result type

`PageButton`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| text | RichText | — | — |  |
| type | InlineButtonType | — | — |  |
| style | flags.0?RichButtonStyle | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| style | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import PageButton
```

Public access: `miniproto.raw.types.PageButton`.

## Result family

[`PageButton`](/reference/telegram/types/results/page-button/)

## Relationships

- Result family: [`PageButton`](/reference/telegram/types/results/page-button/)
- Accepted by: [`pageBlockButtonRow`](/reference/telegram/types/base/page-block-button-row/)

[Schema sources](/reference/telegram/#provenance)
