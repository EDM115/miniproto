---
title: "emojiGroup"
description: "Telegram type emojiGroup returning EmojiGroup."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "emojiGroup"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x7a9abda9"
---

## Signature

```tl
emojiGroup#7a9abda9 title:string icon_emoji_id:long emoticons:Vector<string> = EmojiGroup;
```

## Result type

`EmojiGroup`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| title | string | — | — |  |
| icon_emoji_id | long | — | — |  |
| emoticons | Vector<string> | — | — |  |

## Python binding

```python
from miniproto.raw.types import EmojiGroup
```

Public access: `miniproto.raw.types.EmojiGroup`.

## Result family

[`EmojiGroup`](/reference/telegram/types/results/emoji-group/)

## Relationships

- Result family: [`EmojiGroup`](/reference/telegram/types/results/emoji-group/)
- Related constructors: [`emojiGroupGreeting`](/reference/telegram/types/base/emoji-group-greeting/), [`emojiGroupPremium`](/reference/telegram/types/base/emoji-group-premium/)
- Accepted by: [`messages.emojiGroups`](/reference/telegram/types/messages/emoji-groups/)

[Schema sources](/reference/telegram/#provenance)
