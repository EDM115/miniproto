---
title: "keyboardButtonRow"
description: "Telegram type keyboardButtonRow returning KeyboardButtonRow."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "keyboardButtonRow"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x77608b83"
---

## Signature

```tl
keyboardButtonRow#77608b83 buttons:Vector<KeyboardButton> = KeyboardButtonRow;
```

## Result type

`KeyboardButtonRow`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| buttons | Vector<KeyboardButton> | — | — |  |

## Python binding

```python
from miniproto.raw.types import KeyboardButtonRow
```

Public access: `miniproto.raw.types.KeyboardButtonRow`.

## Result family

[`KeyboardButtonRow`](/reference/telegram/types/results/keyboard-button-row/)

## Relationships

- Result family: [`KeyboardButtonRow`](/reference/telegram/types/results/keyboard-button-row/)
- Accepted by: [`replyKeyboardMarkup`](/reference/telegram/types/base/reply-keyboard-markup/)

[Schema sources](/reference/telegram/#provenance)
