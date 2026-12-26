---
title: "messages.reactionsNotModified"
description: "Telegram type messages.reactionsNotModified returning messages.Reactions."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "messages.reactionsNotModified"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0xb06fdbdf"
---

## Signature

```tl
messages.reactionsNotModified#b06fdbdf = messages.Reactions;
```

## Result type

`messages.Reactions`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| — | — | — | — | This declaration has no parameters. |

## Python binding

```python
from miniproto.raw.types import MessagesReactionsNotModified
```

Public access: `miniproto.raw.types.MessagesReactionsNotModified`.

## Result family

[`messages.Reactions`](/reference/telegram/types/results/messages-reactions/)

## Relationships

- Result family: [`messages.Reactions`](/reference/telegram/types/results/messages-reactions/)
- Related constructors: [`messages.reactions`](/reference/telegram/types/messages/reactions/)
- Returned by: [`messages.getDefaultTagReactions()`](/reference/telegram/functions/messages/get-default-tag-reactions/), [`messages.getRecentReactions()`](/reference/telegram/functions/messages/get-recent-reactions/), [`messages.getTopReactions()`](/reference/telegram/functions/messages/get-top-reactions/)

[Schema sources](/reference/telegram/#provenance)
