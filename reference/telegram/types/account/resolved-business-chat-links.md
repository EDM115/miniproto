# account.resolvedBusinessChatLinks

Source: https://edm115.github.io/miniproto/reference/telegram/types/account/resolved-business-chat-links/

## Signature

```tl
account.resolvedBusinessChatLinks#9a23af21 flags:# peer:Peer message:string entities:flags.0?Vector<MessageEntity> chats:Vector<Chat> users:Vector<User> = account.ResolvedBusinessChatLinks;
```

## Result type

`account.ResolvedBusinessChatLinks`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| peer | Peer | — | — |  |
| message | string | — | — |  |
| entities | flags.0?Vector<MessageEntity> | flags.0 | — |  |
| chats | Vector<Chat> | — | — |  |
| users | Vector<User> | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| entities | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import AccountResolvedBusinessChatLinks
```

Public access: `miniproto.raw.types.AccountResolvedBusinessChatLinks`.

## Result family

[`account.ResolvedBusinessChatLinks`](https://edm115.github.io/miniproto/reference/telegram/types/results/account-resolved-business-chat-links.md)

## Relationships

- Result family: [`account.ResolvedBusinessChatLinks`](https://edm115.github.io/miniproto/reference/telegram/types/results/account-resolved-business-chat-links.md)
- Returned by: [`account.resolveBusinessChatLink()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/resolve-business-chat-link.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
