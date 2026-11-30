---
title: "inputBusinessRecipients"
description: "Telegram type inputBusinessRecipients returning InputBusinessRecipients."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "inputBusinessRecipients"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x6f8b32aa"
---

## Signature

```tl
inputBusinessRecipients#6f8b32aa flags:# existing_chats:flags.0?true new_chats:flags.1?true contacts:flags.2?true non_contacts:flags.3?true exclude_selected:flags.5?true users:flags.4?Vector<InputUser> = InputBusinessRecipients;
```

## Result type

`InputBusinessRecipients`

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

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| existing_chats | 0 | Controlled by `flags`; present when this bit is set. |
| new_chats | 1 | Controlled by `flags`; present when this bit is set. |
| contacts | 2 | Controlled by `flags`; present when this bit is set. |
| non_contacts | 3 | Controlled by `flags`; present when this bit is set. |
| exclude_selected | 5 | Controlled by `flags`; present when this bit is set. |
| users | 4 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import InputBusinessRecipients
```

Public access: `miniproto.raw.types.InputBusinessRecipients`.

## Result family

[`InputBusinessRecipients`](/reference/telegram/types/results/input-business-recipients/)

## Relationships

- Result family: [`InputBusinessRecipients`](/reference/telegram/types/results/input-business-recipients/)
- Accepted by: [`inputBusinessAwayMessage`](/reference/telegram/types/base/input-business-away-message/), [`inputBusinessGreetingMessage`](/reference/telegram/types/base/input-business-greeting-message/)

[Schema sources](/reference/telegram/#provenance)
