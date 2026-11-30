---
title: "emojiGroupPremium"
description: "Telegram type emojiGroupPremium returning EmojiGroup."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "emojiGroupPremium"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x093bcf34"
---

## Signature

```tl
emojiGroupPremium#093bcf34 title:string icon_emoji_id:long = EmojiGroup;
```

## Result type

`EmojiGroup`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| title | string | — | — |  |
| icon_emoji_id | long | — | — |  |

## Python binding

```python
from miniproto.raw.types import EmojiGroupPremium
```

Public access: `miniproto.raw.types.EmojiGroupPremium`.

## Result family

[`EmojiGroup`](/reference/telegram/types/results/emoji-group/)

## Relationships

- Result family: [`EmojiGroup`](/reference/telegram/types/results/emoji-group/)
- Related constructors: [`emojiGroup`](/reference/telegram/types/base/emoji-group/), [`emojiGroupGreeting`](/reference/telegram/types/base/emoji-group-greeting/)
- Accepted by: [`messages.emojiGroups`](/reference/telegram/types/messages/emoji-groups/)

[Schema sources](/reference/telegram/#provenance)
