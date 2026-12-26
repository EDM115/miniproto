---
title: "emojiKeywordsDifference"
description: "Telegram type emojiKeywordsDifference returning EmojiKeywordsDifference."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "emojiKeywordsDifference"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x5cc761bd"
---

## Signature

```tl
emojiKeywordsDifference#5cc761bd lang_code:string from_version:int version:int keywords:Vector<EmojiKeyword> = EmojiKeywordsDifference;
```

## Result type

`EmojiKeywordsDifference`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| lang_code | string | — | — |  |
| from_version | int | — | — |  |
| version | int | — | — |  |
| keywords | Vector<EmojiKeyword> | — | — |  |

## Python binding

```python
from miniproto.raw.types import EmojiKeywordsDifference
```

Public access: `miniproto.raw.types.EmojiKeywordsDifference`.

## Result family

[`EmojiKeywordsDifference`](/reference/telegram/types/results/emoji-keywords-difference/)

## Relationships

- Result family: [`EmojiKeywordsDifference`](/reference/telegram/types/results/emoji-keywords-difference/)
- Returned by: [`messages.getEmojiKeywords()`](/reference/telegram/functions/messages/get-emoji-keywords/), [`messages.getEmojiKeywordsDifference()`](/reference/telegram/functions/messages/get-emoji-keywords-difference/)

[Schema sources](/reference/telegram/#provenance)
