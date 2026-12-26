---
title: "messages.allStickersNotModified"
description: "Telegram type messages.allStickersNotModified returning messages.AllStickers."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "messages.allStickersNotModified"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0xe86602c3"
---

## Signature

```tl
messages.allStickersNotModified#e86602c3 = messages.AllStickers;
```

## Result type

`messages.AllStickers`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| — | — | — | — | This declaration has no parameters. |

## Python binding

```python
from miniproto.raw.types import MessagesAllStickersNotModified
```

Public access: `miniproto.raw.types.MessagesAllStickersNotModified`.

## Result family

[`messages.AllStickers`](/reference/telegram/types/results/messages-all-stickers/)

## Relationships

- Result family: [`messages.AllStickers`](/reference/telegram/types/results/messages-all-stickers/)
- Related constructors: [`messages.allStickers`](/reference/telegram/types/messages/all-stickers/)
- Returned by: [`messages.getAllStickers()`](/reference/telegram/functions/messages/get-all-stickers/), [`messages.getEmojiStickers()`](/reference/telegram/functions/messages/get-emoji-stickers/), [`messages.getMaskStickers()`](/reference/telegram/functions/messages/get-mask-stickers/)

[Schema sources](/reference/telegram/#provenance)
