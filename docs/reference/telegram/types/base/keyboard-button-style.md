---
title: "keyboardButtonStyle"
description: "Telegram type keyboardButtonStyle returning KeyboardButtonStyle."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "keyboardButtonStyle"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x4fdd3430"
---

## Signature

```tl
keyboardButtonStyle#4fdd3430 flags:# bg_primary:flags.0?true bg_danger:flags.1?true bg_success:flags.2?true icon:flags.3?long = KeyboardButtonStyle;
```

## Result type

`KeyboardButtonStyle`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| bg_primary | flags.0?true | flags.0 | — |  |
| bg_danger | flags.1?true | flags.1 | — |  |
| bg_success | flags.2?true | flags.2 | — |  |
| icon | flags.3?long | flags.3 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| bg_primary | 0 | Controlled by `flags`; present when this bit is set. |
| bg_danger | 1 | Controlled by `flags`; present when this bit is set. |
| bg_success | 2 | Controlled by `flags`; present when this bit is set. |
| icon | 3 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import KeyboardButtonStyle
```

Public access: `miniproto.raw.types.KeyboardButtonStyle`.

## Result family

[`KeyboardButtonStyle`](/reference/telegram/types/results/keyboard-button-style/)

## Relationships

- Result family: [`KeyboardButtonStyle`](/reference/telegram/types/results/keyboard-button-style/)
- Accepted by: [`keyboardButton`](/reference/telegram/types/base/keyboard-button/), [`keyboardInlineButton`](/reference/telegram/types/base/keyboard-inline-button/)

[Schema sources](/reference/telegram/#provenance)
