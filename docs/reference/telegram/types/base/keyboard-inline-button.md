---
title: "keyboardInlineButton"
description: "Telegram type keyboardInlineButton returning KeyboardInlineButton."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "keyboardInlineButton"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x11c1a322"
---

## Signature

```tl
keyboardInlineButton#11c1a322 flags:# style:flags.10?KeyboardButtonStyle text:string type:InlineButtonType = KeyboardInlineButton;
```

## Result type

`KeyboardInlineButton`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| style | flags.10?KeyboardButtonStyle | flags.10 | — |  |
| text | string | — | — |  |
| type | InlineButtonType | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| style | 10 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import KeyboardInlineButton
```

Public access: `miniproto.raw.types.KeyboardInlineButton`.

## Result family

[`KeyboardInlineButton`](/reference/telegram/types/results/keyboard-inline-button/)

## Relationships

- Result family: [`KeyboardInlineButton`](/reference/telegram/types/results/keyboard-inline-button/)
- Accepted by: [`keyboardInlineButtonRow`](/reference/telegram/types/base/keyboard-inline-button-row/)

[Schema sources](/reference/telegram/#provenance)
