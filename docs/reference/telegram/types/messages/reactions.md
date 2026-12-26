---
title: "messages.reactions"
description: "Telegram type messages.reactions returning messages.Reactions."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "messages.reactions"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0xeafdf716"
---

## Signature

```tl
messages.reactions#eafdf716 hash:long reactions:Vector<Reaction> = messages.Reactions;
```

## Result type

`messages.Reactions`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| hash | long | — | — |  |
| reactions | Vector<Reaction> | — | — |  |

## Python binding

```python
from miniproto.raw.types import MessagesReactions
```

Public access: `miniproto.raw.types.MessagesReactions`.

## Result family

[`messages.Reactions`](/reference/telegram/types/results/messages-reactions/)

## Relationships

- Result family: [`messages.Reactions`](/reference/telegram/types/results/messages-reactions/)
- Related constructors: [`messages.reactionsNotModified`](/reference/telegram/types/messages/reactions-not-modified/)
- Returned by: [`messages.getDefaultTagReactions()`](/reference/telegram/functions/messages/get-default-tag-reactions/), [`messages.getRecentReactions()`](/reference/telegram/functions/messages/get-recent-reactions/), [`messages.getTopReactions()`](/reference/telegram/functions/messages/get-top-reactions/)

[Schema sources](/reference/telegram/#provenance)
