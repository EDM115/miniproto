---
title: "account.businessChatLinks"
description: "Telegram type account.businessChatLinks returning account.BusinessChatLinks."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "account.businessChatLinks"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "account"
layer: 238
schema_source: "tdlib"
constructor_id: "0xec43a2d1"
---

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

[`account.BusinessChatLinks`](/reference/telegram/types/results/account-business-chat-links/)

## Relationships

- Result family: [`account.BusinessChatLinks`](/reference/telegram/types/results/account-business-chat-links/)
- Returned by: [`account.getBusinessChatLinks()`](/reference/telegram/functions/account/get-business-chat-links/)

[Schema sources](/reference/telegram/#provenance)
