---
title: "messages.availableEffects"
description: "Telegram type messages.availableEffects returning messages.AvailableEffects."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "messages.availableEffects"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0xbddb616e"
---

## Signature

```tl
messages.availableEffects#bddb616e hash:int effects:Vector<AvailableEffect> documents:Vector<Document> = messages.AvailableEffects;
```

## Result type

`messages.AvailableEffects`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| hash | int | — | — |  |
| effects | Vector<AvailableEffect> | — | — |  |
| documents | Vector<Document> | — | — |  |

## Python binding

```python
from miniproto.raw.types import MessagesAvailableEffects
```

Public access: `miniproto.raw.types.MessagesAvailableEffects`.

## Result family

[`messages.AvailableEffects`](/reference/telegram/types/results/messages-available-effects/)

## Relationships

- Result family: [`messages.AvailableEffects`](/reference/telegram/types/results/messages-available-effects/)
- Related constructors: [`messages.availableEffectsNotModified`](/reference/telegram/types/messages/available-effects-not-modified/)
- Returned by: [`messages.getAvailableEffects()`](/reference/telegram/functions/messages/get-available-effects/)

[Schema sources](/reference/telegram/#provenance)
