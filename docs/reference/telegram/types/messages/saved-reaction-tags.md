---
title: "messages.savedReactionTags"
description: "Telegram type messages.savedReactionTags returning messages.SavedReactionTags."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "messages.savedReactionTags"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0x3259950a"
---

## Signature

```tl
messages.savedReactionTags#3259950a tags:Vector<SavedReactionTag> hash:long = messages.SavedReactionTags;
```

## Result type

`messages.SavedReactionTags`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| tags | Vector<SavedReactionTag> | — | — |  |
| hash | long | — | — |  |

## Python binding

```python
from miniproto.raw.types import MessagesSavedReactionTags
```

Public access: `miniproto.raw.types.MessagesSavedReactionTags`.

## Result family

[`messages.SavedReactionTags`](/reference/telegram/types/results/messages-saved-reaction-tags/)

## Relationships

- Result family: [`messages.SavedReactionTags`](/reference/telegram/types/results/messages-saved-reaction-tags/)
- Related constructors: [`messages.savedReactionTagsNotModified`](/reference/telegram/types/messages/saved-reaction-tags-not-modified/)
- Returned by: [`messages.getSavedReactionTags()`](/reference/telegram/functions/messages/get-saved-reaction-tags/)

[Schema sources](/reference/telegram/#provenance)
