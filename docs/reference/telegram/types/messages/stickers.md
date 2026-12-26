---
title: "messages.stickers"
description: "Telegram type messages.stickers returning messages.Stickers."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "messages.stickers"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0x30a6ec7e"
---

## Signature

```tl
messages.stickers#30a6ec7e hash:long stickers:Vector<Document> = messages.Stickers;
```

## Result type

`messages.Stickers`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| hash | long | — | — |  |
| stickers | Vector<Document> | — | — |  |

## Python binding

```python
from miniproto.raw.types import MessagesStickers
```

Public access: `miniproto.raw.types.MessagesStickers`.

## Result family

[`messages.Stickers`](/reference/telegram/types/results/messages-stickers/)

## Relationships

- Result family: [`messages.Stickers`](/reference/telegram/types/results/messages-stickers/)
- Related constructors: [`messages.stickersNotModified`](/reference/telegram/types/messages/stickers-not-modified/)
- Returned by: [`messages.getStickers()`](/reference/telegram/functions/messages/get-stickers/)

[Schema sources](/reference/telegram/#provenance)
