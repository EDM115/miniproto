---
title: "emojiKeyword"
description: "Telegram type emojiKeyword returning EmojiKeyword."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "emojiKeyword"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0xd5b3b9f9"
---

## Signature

```tl
emojiKeyword#d5b3b9f9 keyword:string emoticons:Vector<string> = EmojiKeyword;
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
from miniproto.raw.types import EmojiKeyword
```

Public access: `miniproto.raw.types.EmojiKeyword`.

## Result family

[`EmojiKeyword`](/reference/telegram/types/results/emoji-keyword/)

## Relationships

- Result family: [`EmojiKeyword`](/reference/telegram/types/results/emoji-keyword/)
- Related constructors: [`emojiKeywordDeleted`](/reference/telegram/types/base/emoji-keyword-deleted/)
- Accepted by: [`emojiKeywordsDifference`](/reference/telegram/types/base/emoji-keywords-difference/)

[Schema sources](/reference/telegram/#provenance)
