---
title: "chatTheme"
description: "Telegram type chatTheme returning ChatTheme."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "chatTheme"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0xc3dffc04"
---

## Signature

```tl
chatTheme#c3dffc04 emoticon:string = ChatTheme;
```

## Result type

`ChatTheme`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| emoticon | string | — | — |  |

## Python binding

```python
from miniproto.raw.types import ChatTheme
```

Public access: `miniproto.raw.types.ChatTheme`.

## Result family

[`ChatTheme`](/reference/telegram/types/results/chat-theme/)

## Relationships

- Result family: [`ChatTheme`](/reference/telegram/types/results/chat-theme/)
- Related constructors: [`chatThemeUniqueGift`](/reference/telegram/types/base/chat-theme-unique-gift/)
- Accepted by: [`account.chatThemes`](/reference/telegram/types/account/chat-themes/), [`messageActionSetChatTheme`](/reference/telegram/types/base/message-action-set-chat-theme/), [`userFull`](/reference/telegram/types/base/user-full/)

[Schema sources](/reference/telegram/#provenance)
