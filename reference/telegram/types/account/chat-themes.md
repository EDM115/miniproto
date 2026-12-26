# account.chatThemes

Source: https://edm115.github.io/miniproto/reference/telegram/types/account/chat-themes/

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

[`account.ChatThemes`](https://edm115.github.io/miniproto/reference/telegram/types/results/account-chat-themes.md)

## Relationships

- Result family: [`account.ChatThemes`](https://edm115.github.io/miniproto/reference/telegram/types/results/account-chat-themes.md)
- Related constructors: [`account.chatThemesNotModified`](https://edm115.github.io/miniproto/reference/telegram/types/account/chat-themes-not-modified.md)
- Returned by: [`account.getUniqueGiftChatThemes()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/get-unique-gift-chat-themes.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
