---
title: "chatThemeUniqueGift"
description: "Telegram type chatThemeUniqueGift returning ChatTheme."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "chatThemeUniqueGift"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x3458f9c8"
---

## Signature

```tl
chatThemeUniqueGift#3458f9c8 gift:StarGift theme_settings:Vector<ThemeSettings> = ChatTheme;
```

## Result type

`ChatTheme`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| gift | StarGift | — | — |  |
| theme_settings | Vector<ThemeSettings> | — | — |  |

## Python binding

```python
from miniproto.raw.types import ChatThemeUniqueGift
```

Public access: `miniproto.raw.types.ChatThemeUniqueGift`.

## Result family

[`ChatTheme`](/reference/telegram/types/results/chat-theme/)

## Relationships

- Result family: [`ChatTheme`](/reference/telegram/types/results/chat-theme/)
- Related constructors: [`chatTheme`](/reference/telegram/types/base/chat-theme/)
- Accepted by: [`account.chatThemes`](/reference/telegram/types/account/chat-themes/), [`messageActionSetChatTheme`](/reference/telegram/types/base/message-action-set-chat-theme/), [`userFull`](/reference/telegram/types/base/user-full/)

[Schema sources](/reference/telegram/#provenance)
