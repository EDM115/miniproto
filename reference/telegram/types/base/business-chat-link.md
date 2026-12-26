# businessChatLink

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/business-chat-link/

## Signature

```tl
businessChatLink#b4ae666f flags:# link:string message:string entities:flags.0?Vector<MessageEntity> title:flags.1?string views:int = BusinessChatLink;
```

## Result type

`BusinessChatLink`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| link | string | — | — |  |
| message | string | — | — |  |
| entities | flags.0?Vector<MessageEntity> | flags.0 | — |  |
| title | flags.1?string | flags.1 | — |  |
| views | int | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| entities | 0 | Controlled by `flags`; present when this bit is set. |
| title | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import BusinessChatLink
```

Public access: `miniproto.raw.types.BusinessChatLink`.

## Result family

[`BusinessChatLink`](https://edm115.github.io/miniproto/reference/telegram/types/results/business-chat-link.md)

## Relationships

- Result family: [`BusinessChatLink`](https://edm115.github.io/miniproto/reference/telegram/types/results/business-chat-link.md)
- Accepted by: [`account.businessChatLinks`](https://edm115.github.io/miniproto/reference/telegram/types/account/business-chat-links.md)
- Returned by: [`account.createBusinessChatLink()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/create-business-chat-link.md), [`account.editBusinessChatLink()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/edit-business-chat-link.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
