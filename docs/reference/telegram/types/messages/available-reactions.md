---
title: "messages.availableReactions"
description: "Telegram type messages.availableReactions returning messages.AvailableReactions."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "messages.availableReactions"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0x768e3aad"
---

## Signature

```tl
messages.availableReactions#768e3aad hash:int reactions:Vector<AvailableReaction> = messages.AvailableReactions;
```

## Result type

`messages.AvailableReactions`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| hash | int | — | — |  |
| reactions | Vector<AvailableReaction> | — | — |  |

## Python binding

```python
from miniproto.raw.types import MessagesAvailableReactions
```

Public access: `miniproto.raw.types.MessagesAvailableReactions`.

## Result family

[`messages.AvailableReactions`](/reference/telegram/types/results/messages-available-reactions/)

## Relationships

- Result family: [`messages.AvailableReactions`](/reference/telegram/types/results/messages-available-reactions/)
- Related constructors: [`messages.availableReactionsNotModified`](/reference/telegram/types/messages/available-reactions-not-modified/)
- Returned by: [`messages.getAvailableReactions()`](/reference/telegram/functions/messages/get-available-reactions/)

[Schema sources](/reference/telegram/#provenance)
