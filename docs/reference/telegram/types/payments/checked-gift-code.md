---
title: "payments.checkedGiftCode"
description: "Telegram type payments.checkedGiftCode returning payments.CheckedGiftCode."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "payments.checkedGiftCode"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "payments"
layer: 238
schema_source: "tdlib"
constructor_id: "0xeb983f8f"
---

## Signature

```tl
payments.checkedGiftCode#eb983f8f flags:# via_giveaway:flags.2?true from_id:flags.4?Peer giveaway_msg_id:flags.3?int to_id:flags.0?long date:int days:int used_date:flags.1?int chats:Vector<Chat> users:Vector<User> = payments.CheckedGiftCode;
```

## Result type

`payments.CheckedGiftCode`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| via_giveaway | flags.2?true | flags.2 | — |  |
| from_id | flags.4?Peer | flags.4 | — |  |
| giveaway_msg_id | flags.3?int | flags.3 | — |  |
| to_id | flags.0?long | flags.0 | — |  |
| date | int | — | — |  |
| days | int | — | — |  |
| used_date | flags.1?int | flags.1 | — |  |
| chats | Vector<Chat> | — | — |  |
| users | Vector<User> | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| via_giveaway | 2 | Controlled by `flags`; present when this bit is set. |
| from_id | 4 | Controlled by `flags`; present when this bit is set. |
| giveaway_msg_id | 3 | Controlled by `flags`; present when this bit is set. |
| to_id | 0 | Controlled by `flags`; present when this bit is set. |
| used_date | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import PaymentsCheckedGiftCode
```

Public access: `miniproto.raw.types.PaymentsCheckedGiftCode`.

## Result family

[`payments.CheckedGiftCode`](/reference/telegram/types/results/payments-checked-gift-code/)

## Relationships

- Result family: [`payments.CheckedGiftCode`](/reference/telegram/types/results/payments-checked-gift-code/)
- Returned by: [`payments.checkGiftCode()`](/reference/telegram/functions/payments/check-gift-code/)

[Schema sources](/reference/telegram/#provenance)
