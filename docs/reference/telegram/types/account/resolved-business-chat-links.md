---
title: "account.resolvedBusinessChatLinks"
description: "Telegram type account.resolvedBusinessChatLinks returning account.ResolvedBusinessChatLinks."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "account.resolvedBusinessChatLinks"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "account"
layer: 238
schema_source: "tdlib"
constructor_id: "0x9a23af21"
---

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

[`account.ResolvedBusinessChatLinks`](/reference/telegram/types/results/account-resolved-business-chat-links/)

## Relationships

- Result family: [`account.ResolvedBusinessChatLinks`](/reference/telegram/types/results/account-resolved-business-chat-links/)
- Returned by: [`account.resolveBusinessChatLink()`](/reference/telegram/functions/account/resolve-business-chat-link/)

[Schema sources](/reference/telegram/#provenance)
