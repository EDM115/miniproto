---
title: "savedReactionTag"
description: "Telegram type savedReactionTag returning SavedReactionTag."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "savedReactionTag"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0xcb6ff828"
---

## Signature

```tl
savedReactionTag#cb6ff828 flags:# reaction:Reaction title:flags.0?string count:int = SavedReactionTag;
```

## Result type

`SavedReactionTag`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| reaction | Reaction | — | — |  |
| title | flags.0?string | flags.0 | — |  |
| count | int | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| title | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import SavedReactionTag
```

Public access: `miniproto.raw.types.SavedReactionTag`.

## Result family

[`SavedReactionTag`](/reference/telegram/types/results/saved-reaction-tag/)

## Relationships

- Result family: [`SavedReactionTag`](/reference/telegram/types/results/saved-reaction-tag/)
- Accepted by: [`messages.savedReactionTags`](/reference/telegram/types/messages/saved-reaction-tags/)

[Schema sources](/reference/telegram/#provenance)
