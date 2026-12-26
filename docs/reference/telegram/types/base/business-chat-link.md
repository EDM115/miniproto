---
title: "businessChatLink"
description: "Telegram type businessChatLink returning BusinessChatLink."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "businessChatLink"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0xb4ae666f"
---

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

[`BusinessChatLink`](/reference/telegram/types/results/business-chat-link/)

## Relationships

- Result family: [`BusinessChatLink`](/reference/telegram/types/results/business-chat-link/)
- Accepted by: [`account.businessChatLinks`](/reference/telegram/types/account/business-chat-links/)
- Returned by: [`account.createBusinessChatLink()`](/reference/telegram/functions/account/create-business-chat-link/), [`account.editBusinessChatLink()`](/reference/telegram/functions/account/edit-business-chat-link/)

[Schema sources](/reference/telegram/#provenance)
