---
title: "emojiLanguage"
description: "Telegram type emojiLanguage returning EmojiLanguage."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "emojiLanguage"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0xb3fb5361"
---

## Signature

```tl
emojiLanguage#b3fb5361 lang_code:string = EmojiLanguage;
```

## Result type

`EmojiLanguage`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| lang_code | string | — | — |  |

## Python binding

```python
from miniproto.raw.types import EmojiLanguage
```

Public access: `miniproto.raw.types.EmojiLanguage`.

## Result family

[`EmojiLanguage`](/reference/telegram/types/results/emoji-language/)

## Relationships

- Result family: [`EmojiLanguage`](/reference/telegram/types/results/emoji-language/)
- Returned by: [`messages.getEmojiKeywordsLanguages()`](/reference/telegram/functions/messages/get-emoji-keywords-languages/)

[Schema sources](/reference/telegram/#provenance)
