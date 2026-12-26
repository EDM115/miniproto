---
title: "messages.archivedStickers"
description: "Telegram type messages.archivedStickers returning messages.ArchivedStickers."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "messages.archivedStickers"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0x4fcba9c8"
---

## Signature

```tl
messages.archivedStickers#4fcba9c8 count:int sets:Vector<StickerSetCovered> = messages.ArchivedStickers;
```

## Result type

`messages.ArchivedStickers`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| count | int | — | — |  |
| sets | Vector<StickerSetCovered> | — | — |  |

## Python binding

```python
from miniproto.raw.types import MessagesArchivedStickers
```

Public access: `miniproto.raw.types.MessagesArchivedStickers`.

## Result family

[`messages.ArchivedStickers`](/reference/telegram/types/results/messages-archived-stickers/)

## Relationships

- Result family: [`messages.ArchivedStickers`](/reference/telegram/types/results/messages-archived-stickers/)
- Returned by: [`messages.getArchivedStickers()`](/reference/telegram/functions/messages/get-archived-stickers/)

[Schema sources](/reference/telegram/#provenance)
