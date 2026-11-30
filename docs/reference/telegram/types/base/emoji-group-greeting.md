---
title: "emojiGroupGreeting"
description: "Telegram type emojiGroupGreeting returning EmojiGroup."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "emojiGroupGreeting"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x80d26cc7"
---

## Signature

```tl
emojiGroupGreeting#80d26cc7 title:string icon_emoji_id:long emoticons:Vector<string> = EmojiGroup;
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
from miniproto.raw.types import EmojiGroupGreeting
```

Public access: `miniproto.raw.types.EmojiGroupGreeting`.

## Result family

[`EmojiGroup`](/reference/telegram/types/results/emoji-group/)

## Relationships

- Result family: [`EmojiGroup`](/reference/telegram/types/results/emoji-group/)
- Related constructors: [`emojiGroup`](/reference/telegram/types/base/emoji-group/), [`emojiGroupPremium`](/reference/telegram/types/base/emoji-group-premium/)
- Accepted by: [`messages.emojiGroups`](/reference/telegram/types/messages/emoji-groups/)

[Schema sources](/reference/telegram/#provenance)
