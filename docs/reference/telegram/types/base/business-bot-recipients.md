---
title: "businessBotRecipients"
description: "Telegram type businessBotRecipients returning BusinessBotRecipients."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "businessBotRecipients"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0xb88cf373"
---

## Signature

```tl
businessBotRecipients#b88cf373 flags:# existing_chats:flags.0?true new_chats:flags.1?true contacts:flags.2?true non_contacts:flags.3?true exclude_selected:flags.5?true users:flags.4?Vector<long> exclude_users:flags.6?Vector<long> = BusinessBotRecipients;
```

## Result type

`BusinessBotRecipients`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| existing_chats | flags.0?true | flags.0 | — |  |
| new_chats | flags.1?true | flags.1 | — |  |
| contacts | flags.2?true | flags.2 | — |  |
| non_contacts | flags.3?true | flags.3 | — |  |
| exclude_selected | flags.5?true | flags.5 | — |  |
| users | flags.4?Vector<long> | flags.4 | — |  |
| exclude_users | flags.6?Vector<long> | flags.6 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| existing_chats | 0 | Controlled by `flags`; present when this bit is set. |
| new_chats | 1 | Controlled by `flags`; present when this bit is set. |
| contacts | 2 | Controlled by `flags`; present when this bit is set. |
| non_contacts | 3 | Controlled by `flags`; present when this bit is set. |
| exclude_selected | 5 | Controlled by `flags`; present when this bit is set. |
| users | 4 | Controlled by `flags`; present when this bit is set. |
| exclude_users | 6 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import BusinessBotRecipients
```

Public access: `miniproto.raw.types.BusinessBotRecipients`.

## Result family

[`BusinessBotRecipients`](/reference/telegram/types/results/business-bot-recipients/)

## Relationships

- Result family: [`BusinessBotRecipients`](/reference/telegram/types/results/business-bot-recipients/)
- Accepted by: [`connectedBot`](/reference/telegram/types/base/connected-bot/)

[Schema sources](/reference/telegram/#provenance)
