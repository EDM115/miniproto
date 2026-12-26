---
title: "emojiURL"
description: "Telegram type emojiURL returning EmojiURL."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "emojiURL"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0xa575739d"
---

## Signature

```tl
emojiURL#a575739d url:string = EmojiURL;
```

## Result type

`EmojiURL`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| url | string | — | — |  |

## Python binding

```python
from miniproto.raw.types import EmojiURL
```

Public access: `miniproto.raw.types.EmojiURL`.

## Result family

[`EmojiURL`](/reference/telegram/types/results/emoji-url/)

## Relationships

- Result family: [`EmojiURL`](/reference/telegram/types/results/emoji-url/)
- Returned by: [`messages.getEmojiURL()`](/reference/telegram/functions/messages/get-emoji-url/)

[Schema sources](/reference/telegram/#provenance)
