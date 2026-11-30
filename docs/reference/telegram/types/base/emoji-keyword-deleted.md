---
title: "emojiKeywordDeleted"
description: "Telegram type emojiKeywordDeleted returning EmojiKeyword."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "emojiKeywordDeleted"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x236df622"
---

## Signature

```tl
emojiKeywordDeleted#236df622 keyword:string emoticons:Vector<string> = EmojiKeyword;
```

## Result type

`EmojiKeyword`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| keyword | string | — | — |  |
| emoticons | Vector<string> | — | — |  |

## Python binding

```python
from miniproto.raw.types import EmojiKeywordDeleted
```

Public access: `miniproto.raw.types.EmojiKeywordDeleted`.

## Result family

[`EmojiKeyword`](/reference/telegram/types/results/emoji-keyword/)

## Relationships

- Result family: [`EmojiKeyword`](/reference/telegram/types/results/emoji-keyword/)
- Related constructors: [`emojiKeyword`](/reference/telegram/types/base/emoji-keyword/)
- Accepted by: [`emojiKeywordsDifference`](/reference/telegram/types/base/emoji-keywords-difference/)

[Schema sources](/reference/telegram/#provenance)
