---
title: "richButtonStyle"
description: "Telegram type richButtonStyle returning RichButtonStyle."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "richButtonStyle"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x03c610bd"
---

## Signature

```tl
richButtonStyle#03c610bd flags:# bg_primary:flags.0?true bg_danger:flags.1?true bg_success:flags.2?true link:flags.3?true = RichButtonStyle;
```

## Result type

`RichButtonStyle`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| bg_primary | flags.0?true | flags.0 | — |  |
| bg_danger | flags.1?true | flags.1 | — |  |
| bg_success | flags.2?true | flags.2 | — |  |
| link | flags.3?true | flags.3 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| bg_primary | 0 | Controlled by `flags`; present when this bit is set. |
| bg_danger | 1 | Controlled by `flags`; present when this bit is set. |
| bg_success | 2 | Controlled by `flags`; present when this bit is set. |
| link | 3 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import RichButtonStyle
```

Public access: `miniproto.raw.types.RichButtonStyle`.

## Result family

[`RichButtonStyle`](/reference/telegram/types/results/rich-button-style/)

## Relationships

- Result family: [`RichButtonStyle`](/reference/telegram/types/results/rich-button-style/)
- Accepted by: [`pageButton`](/reference/telegram/types/base/page-button/), [`textButton`](/reference/telegram/types/base/text-button/)

[Schema sources](/reference/telegram/#provenance)
