---
title: "savedStarGift"
description: "Telegram type savedStarGift returning SavedStarGift."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "savedStarGift"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x41df43fc"
---

## Signature

```tl
savedStarGift#41df43fc flags:# name_hidden:flags.0?true unsaved:flags.5?true refunded:flags.9?true can_upgrade:flags.10?true pinned_to_top:flags.12?true upgrade_separate:flags.17?true from_id:flags.1?Peer date:int gift:StarGift message:flags.2?TextWithEntities msg_id:flags.3?int saved_id:flags.11?long convert_stars:flags.4?long upgrade_stars:flags.6?long can_export_at:flags.7?int transfer_stars:flags.8?long can_transfer_at:flags.13?int can_resell_at:flags.14?int collection_id:flags.15?Vector<int> prepaid_upgrade_hash:flags.16?string drop_original_details_stars:flags.18?long gift_num:flags.19?int can_craft_at:flags.20?int = SavedStarGift;
```

## Result type

`SavedStarGift`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| name_hidden | flags.0?true | flags.0 | — |  |
| unsaved | flags.5?true | flags.5 | — |  |
| refunded | flags.9?true | flags.9 | — |  |
| can_upgrade | flags.10?true | flags.10 | — |  |
| pinned_to_top | flags.12?true | flags.12 | — |  |
| upgrade_separate | flags.17?true | flags.17 | — |  |
| from_id | flags.1?Peer | flags.1 | — |  |
| date | int | — | — |  |
| gift | StarGift | — | — |  |
| message | flags.2?TextWithEntities | flags.2 | — |  |
| msg_id | flags.3?int | flags.3 | — |  |
| saved_id | flags.11?long | flags.11 | — |  |
| convert_stars | flags.4?long | flags.4 | — |  |
| upgrade_stars | flags.6?long | flags.6 | — |  |
| can_export_at | flags.7?int | flags.7 | — |  |
| transfer_stars | flags.8?long | flags.8 | — |  |
| can_transfer_at | flags.13?int | flags.13 | — |  |
| can_resell_at | flags.14?int | flags.14 | — |  |
| collection_id | flags.15?Vector<int> | flags.15 | — |  |
| prepaid_upgrade_hash | flags.16?string | flags.16 | — |  |
| drop_original_details_stars | flags.18?long | flags.18 | — |  |
| gift_num | flags.19?int | flags.19 | — |  |
| can_craft_at | flags.20?int | flags.20 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| name_hidden | 0 | Controlled by `flags`; present when this bit is set. |
| unsaved | 5 | Controlled by `flags`; present when this bit is set. |
| refunded | 9 | Controlled by `flags`; present when this bit is set. |
| can_upgrade | 10 | Controlled by `flags`; present when this bit is set. |
| pinned_to_top | 12 | Controlled by `flags`; present when this bit is set. |
| upgrade_separate | 17 | Controlled by `flags`; present when this bit is set. |
| from_id | 1 | Controlled by `flags`; present when this bit is set. |
| message | 2 | Controlled by `flags`; present when this bit is set. |
| msg_id | 3 | Controlled by `flags`; present when this bit is set. |
| saved_id | 11 | Controlled by `flags`; present when this bit is set. |
| convert_stars | 4 | Controlled by `flags`; present when this bit is set. |
| upgrade_stars | 6 | Controlled by `flags`; present when this bit is set. |
| can_export_at | 7 | Controlled by `flags`; present when this bit is set. |
| transfer_stars | 8 | Controlled by `flags`; present when this bit is set. |
| can_transfer_at | 13 | Controlled by `flags`; present when this bit is set. |
| can_resell_at | 14 | Controlled by `flags`; present when this bit is set. |
| collection_id | 15 | Controlled by `flags`; present when this bit is set. |
| prepaid_upgrade_hash | 16 | Controlled by `flags`; present when this bit is set. |
| drop_original_details_stars | 18 | Controlled by `flags`; present when this bit is set. |
| gift_num | 19 | Controlled by `flags`; present when this bit is set. |
| can_craft_at | 20 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import SavedStarGift
```

Public access: `miniproto.raw.types.SavedStarGift`.

## Result family

[`SavedStarGift`](/reference/telegram/types/results/saved-star-gift/)

## Relationships

- Result family: [`SavedStarGift`](/reference/telegram/types/results/saved-star-gift/)
- Accepted by: [`payments.savedStarGifts`](/reference/telegram/types/payments/saved-star-gifts/)

[Schema sources](/reference/telegram/#provenance)
