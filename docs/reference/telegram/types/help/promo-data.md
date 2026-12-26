---
title: "help.promoData"
description: "Telegram type help.promoData returning help.PromoData."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "help.promoData"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "help"
layer: 238
schema_source: "tdlib"
constructor_id: "0x08a4d87a"
---

## Signature

```tl
help.promoData#08a4d87a flags:# proxy:flags.0?true expires:int peer:flags.3?Peer psa_type:flags.1?string psa_message:flags.2?string pending_suggestions:Vector<string> dismissed_suggestions:Vector<string> custom_pending_suggestion:flags.4?PendingSuggestion chats:Vector<Chat> users:Vector<User> = help.PromoData;
```

## Result type

`help.PromoData`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| proxy | flags.0?true | flags.0 | — |  |
| expires | int | — | — |  |
| peer | flags.3?Peer | flags.3 | — |  |
| psa_type | flags.1?string | flags.1 | — |  |
| psa_message | flags.2?string | flags.2 | — |  |
| pending_suggestions | Vector<string> | — | — |  |
| dismissed_suggestions | Vector<string> | — | — |  |
| custom_pending_suggestion | flags.4?PendingSuggestion | flags.4 | — |  |
| chats | Vector<Chat> | — | — |  |
| users | Vector<User> | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| proxy | 0 | Controlled by `flags`; present when this bit is set. |
| peer | 3 | Controlled by `flags`; present when this bit is set. |
| psa_type | 1 | Controlled by `flags`; present when this bit is set. |
| psa_message | 2 | Controlled by `flags`; present when this bit is set. |
| custom_pending_suggestion | 4 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import HelpPromoData
```

Public access: `miniproto.raw.types.HelpPromoData`.

## Result family

[`help.PromoData`](/reference/telegram/types/results/help-promo-data/)

## Relationships

- Result family: [`help.PromoData`](/reference/telegram/types/results/help-promo-data/)
- Related constructors: [`help.promoDataEmpty`](/reference/telegram/types/help/promo-data-empty/)
- Returned by: [`help.getPromoData()`](/reference/telegram/functions/help/get-promo-data/)

[Schema sources](/reference/telegram/#provenance)
