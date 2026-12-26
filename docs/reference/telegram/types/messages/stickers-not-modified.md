---
title: "messages.stickersNotModified"
description: "Telegram type messages.stickersNotModified returning messages.Stickers."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "messages.stickersNotModified"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0xf1749a22"
---

## Signature

```tl
messages.stickersNotModified#f1749a22 = messages.Stickers;
```

## Result type

`messages.Stickers`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| — | — | — | — | This declaration has no parameters. |

## Python binding

```python
from miniproto.raw.types import MessagesStickersNotModified
```

Public access: `miniproto.raw.types.MessagesStickersNotModified`.

## Result family

[`messages.Stickers`](/reference/telegram/types/results/messages-stickers/)

## Relationships

- Result family: [`messages.Stickers`](/reference/telegram/types/results/messages-stickers/)
- Related constructors: [`messages.stickers`](/reference/telegram/types/messages/stickers/)
- Returned by: [`messages.getStickers()`](/reference/telegram/functions/messages/get-stickers/)

[Schema sources](/reference/telegram/#provenance)
