---
title: "messages.translateResult"
description: "Telegram type messages.translateResult returning messages.TranslatedText."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "messages.translateResult"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0x33db32f8"
---

## Signature

```tl
messages.translateResult#33db32f8 result:Vector<TextWithEntities> = messages.TranslatedText;
```

## Result type

`messages.TranslatedText`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| result | Vector<TextWithEntities> | — | — |  |

## Python binding

```python
from miniproto.raw.types import MessagesTranslateResult
```

Public access: `miniproto.raw.types.MessagesTranslateResult`.

## Result family

[`messages.TranslatedText`](/reference/telegram/types/results/messages-translated-text/)

## Relationships

- Result family: [`messages.TranslatedText`](/reference/telegram/types/results/messages-translated-text/)
- Returned by: [`feed.translatePosts()`](/reference/telegram/functions/feed/translate-posts/), [`messages.translateText()`](/reference/telegram/functions/messages/translate-text/)

[Schema sources](/reference/telegram/#provenance)
