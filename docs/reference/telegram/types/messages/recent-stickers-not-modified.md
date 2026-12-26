---
title: "messages.recentStickersNotModified"
description: "Telegram type messages.recentStickersNotModified returning messages.RecentStickers."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "messages.recentStickersNotModified"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0x0b17f890"
---

## Signature

```tl
messages.recentStickersNotModified#0b17f890 = messages.RecentStickers;
```

## Result type

`messages.RecentStickers`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| — | — | — | — | This declaration has no parameters. |

## Python binding

```python
from miniproto.raw.types import MessagesRecentStickersNotModified
```

Public access: `miniproto.raw.types.MessagesRecentStickersNotModified`.

## Result family

[`messages.RecentStickers`](/reference/telegram/types/results/messages-recent-stickers/)

## Relationships

- Result family: [`messages.RecentStickers`](/reference/telegram/types/results/messages-recent-stickers/)
- Related constructors: [`messages.recentStickers`](/reference/telegram/types/messages/recent-stickers/)
- Returned by: [`messages.getRecentStickers()`](/reference/telegram/functions/messages/get-recent-stickers/)

[Schema sources](/reference/telegram/#provenance)
