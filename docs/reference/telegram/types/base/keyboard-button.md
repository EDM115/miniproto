---
title: "keyboardButton"
description: "Telegram type keyboardButton returning KeyboardButton."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "keyboardButton"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x2f67a72f"
---

## Signature

```tl
keyboardButton#2f67a72f flags:# style:flags.10?KeyboardButtonStyle text:string type:ButtonType = KeyboardButton;
```

## Result type

`KeyboardButton`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| style | flags.10?KeyboardButtonStyle | flags.10 | — |  |
| text | string | — | — |  |
| type | ButtonType | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| style | 10 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import KeyboardButton
```

Public access: `miniproto.raw.types.KeyboardButton`.

## Result family

[`KeyboardButton`](/reference/telegram/types/results/keyboard-button/)

## Relationships

- Result family: [`KeyboardButton`](/reference/telegram/types/results/keyboard-button/)
- Accepted by: [`bots.requestWebViewButton()`](/reference/telegram/functions/bots/request-web-view-button/), [`keyboardButtonRow`](/reference/telegram/types/base/keyboard-button-row/)
- Returned by: [`bots.getRequestedWebViewButton()`](/reference/telegram/functions/bots/get-requested-web-view-button/)

[Schema sources](/reference/telegram/#provenance)
