---
title: "inputChatTheme"
description: "Telegram type inputChatTheme returning InputChatTheme."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "inputChatTheme"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0xc93de95c"
---

## Signature

```tl
inputChatTheme#c93de95c emoticon:string = InputChatTheme;
```

## Result type

`InputChatTheme`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| emoticon | string | — | — |  |

## Python binding

```python
from miniproto.raw.types import InputChatTheme
```

Public access: `miniproto.raw.types.InputChatTheme`.

## Result family

[`InputChatTheme`](/reference/telegram/types/results/input-chat-theme/)

## Relationships

- Result family: [`InputChatTheme`](/reference/telegram/types/results/input-chat-theme/)
- Related constructors: [`inputChatThemeEmpty`](/reference/telegram/types/base/input-chat-theme-empty/), [`inputChatThemeUniqueGift`](/reference/telegram/types/base/input-chat-theme-unique-gift/)
- Accepted by: [`messages.setChatTheme()`](/reference/telegram/functions/messages/set-chat-theme/)

[Schema sources](/reference/telegram/#provenance)
