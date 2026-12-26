---
title: "messages.savedGifs"
description: "Telegram type messages.savedGifs returning messages.SavedGifs."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "messages.savedGifs"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0x84a02a0d"
---

## Signature

```tl
messages.savedGifs#84a02a0d hash:long gifs:Vector<Document> = messages.SavedGifs;
```

## Result type

`messages.SavedGifs`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| hash | long | — | — |  |
| gifs | Vector<Document> | — | — |  |

## Python binding

```python
from miniproto.raw.types import MessagesSavedGifs
```

Public access: `miniproto.raw.types.MessagesSavedGifs`.

## Result family

[`messages.SavedGifs`](/reference/telegram/types/results/messages-saved-gifs/)

## Relationships

- Result family: [`messages.SavedGifs`](/reference/telegram/types/results/messages-saved-gifs/)
- Related constructors: [`messages.savedGifsNotModified`](/reference/telegram/types/messages/saved-gifs-not-modified/)
- Returned by: [`messages.getSavedGifs()`](/reference/telegram/functions/messages/get-saved-gifs/)

[Schema sources](/reference/telegram/#provenance)
