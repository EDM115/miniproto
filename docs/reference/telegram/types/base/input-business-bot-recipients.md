---
title: "inputBusinessBotRecipients"
description: "Telegram type inputBusinessBotRecipients returning InputBusinessBotRecipients."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "inputBusinessBotRecipients"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0xc4e5921e"
---

## Signature

```tl
inputBusinessBotRecipients#c4e5921e flags:# existing_chats:flags.0?true new_chats:flags.1?true contacts:flags.2?true non_contacts:flags.3?true exclude_selected:flags.5?true users:flags.4?Vector<InputUser> exclude_users:flags.6?Vector<InputUser> = InputBusinessBotRecipients;
```

## Result type

`InputBusinessBotRecipients`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| existing_chats | flags.0?true | flags.0 | — |  |
| new_chats | flags.1?true | flags.1 | — |  |
| contacts | flags.2?true | flags.2 | — |  |
| non_contacts | flags.3?true | flags.3 | — |  |
| exclude_selected | flags.5?true | flags.5 | — |  |
| users | flags.4?Vector<InputUser> | flags.4 | — |  |
| exclude_users | flags.6?Vector<InputUser> | flags.6 | — |  |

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
from miniproto.raw.types import InputBusinessBotRecipients
```

Public access: `miniproto.raw.types.InputBusinessBotRecipients`.

## Result family

[`InputBusinessBotRecipients`](/reference/telegram/types/results/input-business-bot-recipients/)

## Relationships

- Result family: [`InputBusinessBotRecipients`](/reference/telegram/types/results/input-business-bot-recipients/)
- Accepted by: [`account.updateConnectedBot()`](/reference/telegram/functions/account/update-connected-bot/)

[Schema sources](/reference/telegram/#provenance)
