# account.businessChatLinks

Source: https://edm115.github.io/miniproto/reference/telegram/types/account/business-chat-links/

## Signature

```tl
account.businessChatLinks#ec43a2d1 links:Vector<BusinessChatLink> chats:Vector<Chat> users:Vector<User> = account.BusinessChatLinks;
```

## Result type

`account.BusinessChatLinks`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| links | Vector<BusinessChatLink> | — | — |  |
| chats | Vector<Chat> | — | — |  |
| users | Vector<User> | — | — |  |

## Python binding

```python
from miniproto.raw.types import AccountBusinessChatLinks
```

Public access: `miniproto.raw.types.AccountBusinessChatLinks`.

## Result family

[`account.BusinessChatLinks`](https://edm115.github.io/miniproto/reference/telegram/types/results/account-business-chat-links.md)

## Relationships

- Result family: [`account.BusinessChatLinks`](https://edm115.github.io/miniproto/reference/telegram/types/results/account-business-chat-links.md)
- Returned by: [`account.getBusinessChatLinks()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/get-business-chat-links.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
