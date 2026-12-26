---
title: "messages.myStickers"
description: "Telegram type messages.myStickers returning messages.MyStickers."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "messages.myStickers"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0xfaff629d"
---

## Signature

```tl
messages.myStickers#faff629d count:int sets:Vector<StickerSetCovered> = messages.MyStickers;
```

## Result type

`messages.MyStickers`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| count | int | — | — |  |
| sets | Vector<StickerSetCovered> | — | — |  |

## Python binding

```python
from miniproto.raw.types import MessagesMyStickers
```

Public access: `miniproto.raw.types.MessagesMyStickers`.

## Result family

[`messages.MyStickers`](/reference/telegram/types/results/messages-my-stickers/)

## Relationships

- Result family: [`messages.MyStickers`](/reference/telegram/types/results/messages-my-stickers/)
- Returned by: [`messages.getMyStickers()`](/reference/telegram/functions/messages/get-my-stickers/)

[Schema sources](/reference/telegram/#provenance)
