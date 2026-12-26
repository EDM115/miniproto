---
title: "account.chatThemes"
description: "Telegram type account.chatThemes returning account.ChatThemes."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "account.chatThemes"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "account"
layer: 238
schema_source: "tdlib"
constructor_id: "0xbe098173"
---

## Signature

```tl
account.chatThemes#be098173 flags:# hash:long themes:Vector<ChatTheme> chats:Vector<Chat> users:Vector<User> next_offset:flags.0?string = account.ChatThemes;
```

## Result type

`account.ChatThemes`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| hash | long | — | — |  |
| themes | Vector<ChatTheme> | — | — |  |
| chats | Vector<Chat> | — | — |  |
| users | Vector<User> | — | — |  |
| next_offset | flags.0?string | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| next_offset | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import AccountChatThemes
```

Public access: `miniproto.raw.types.AccountChatThemes`.

## Result family

[`account.ChatThemes`](/reference/telegram/types/results/account-chat-themes/)

## Relationships

- Result family: [`account.ChatThemes`](/reference/telegram/types/results/account-chat-themes/)
- Related constructors: [`account.chatThemesNotModified`](/reference/telegram/types/account/chat-themes-not-modified/)
- Returned by: [`account.getUniqueGiftChatThemes()`](/reference/telegram/functions/account/get-unique-gift-chat-themes/)

[Schema sources](/reference/telegram/#provenance)
