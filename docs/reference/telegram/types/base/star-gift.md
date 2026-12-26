---
title: "starGift"
description: "Telegram type starGift returning StarGift."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "starGift"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x313a9547"
---

## Signature

```tl
starGift#313a9547 flags:# limited:flags.0?true sold_out:flags.1?true birthday:flags.2?true require_premium:flags.7?true limited_per_user:flags.8?true peer_color_available:flags.10?true auction:flags.11?true new:flags.14?true id:long sticker:Document stars:long availability_remains:flags.0?int availability_total:flags.0?int availability_resale:flags.4?long convert_stars:long first_sale_date:flags.1?int last_sale_date:flags.1?int upgrade_stars:flags.3?long resell_min_stars:flags.4?long title:flags.5?string released_by:flags.6?Peer per_user_total:flags.8?int per_user_remains:flags.8?int locked_until_date:flags.9?int auction_slug:flags.11?string gifts_per_round:flags.11?int auction_start_date:flags.11?int upgrade_variants:flags.12?int background:flags.13?StarGiftBackground = StarGift;
```

## Result type

`StarGift`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| limited | flags.0?true | flags.0 | — |  |
| sold_out | flags.1?true | flags.1 | — |  |
| birthday | flags.2?true | flags.2 | — |  |
| require_premium | flags.7?true | flags.7 | — |  |
| limited_per_user | flags.8?true | flags.8 | — |  |
| peer_color_available | flags.10?true | flags.10 | — |  |
| auction | flags.11?true | flags.11 | — |  |
| new | flags.14?true | flags.14 | — |  |
| id | long | — | — |  |
| sticker | Document | — | — |  |
| stars | long | — | — |  |
| availability_remains | flags.0?int | flags.0 | — |  |
| availability_total | flags.0?int | flags.0 | — |  |
| availability_resale | flags.4?long | flags.4 | — |  |
| convert_stars | long | — | — |  |
| first_sale_date | flags.1?int | flags.1 | — |  |
| last_sale_date | flags.1?int | flags.1 | — |  |
| upgrade_stars | flags.3?long | flags.3 | — |  |
| resell_min_stars | flags.4?long | flags.4 | — |  |
| title | flags.5?string | flags.5 | — |  |
| released_by | flags.6?Peer | flags.6 | — |  |
| per_user_total | flags.8?int | flags.8 | — |  |
| per_user_remains | flags.8?int | flags.8 | — |  |
| locked_until_date | flags.9?int | flags.9 | — |  |
| auction_slug | flags.11?string | flags.11 | — |  |
| gifts_per_round | flags.11?int | flags.11 | — |  |
| auction_start_date | flags.11?int | flags.11 | — |  |
| upgrade_variants | flags.12?int | flags.12 | — |  |
| background | flags.13?StarGiftBackground | flags.13 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| limited | 0 | Controlled by `flags`; present when this bit is set. |
| sold_out | 1 | Controlled by `flags`; present when this bit is set. |
| birthday | 2 | Controlled by `flags`; present when this bit is set. |
| require_premium | 7 | Controlled by `flags`; present when this bit is set. |
| limited_per_user | 8 | Controlled by `flags`; present when this bit is set. |
| peer_color_available | 10 | Controlled by `flags`; present when this bit is set. |
| auction | 11 | Controlled by `flags`; present when this bit is set. |
| new | 14 | Controlled by `flags`; present when this bit is set. |
| availability_remains | 0 | Controlled by `flags`; present when this bit is set. |
| availability_total | 0 | Controlled by `flags`; present when this bit is set. |
| availability_resale | 4 | Controlled by `flags`; present when this bit is set. |
| first_sale_date | 1 | Controlled by `flags`; present when this bit is set. |
| last_sale_date | 1 | Controlled by `flags`; present when this bit is set. |
| upgrade_stars | 3 | Controlled by `flags`; present when this bit is set. |
| resell_min_stars | 4 | Controlled by `flags`; present when this bit is set. |
| title | 5 | Controlled by `flags`; present when this bit is set. |
| released_by | 6 | Controlled by `flags`; present when this bit is set. |
| per_user_total | 8 | Controlled by `flags`; present when this bit is set. |
| per_user_remains | 8 | Controlled by `flags`; present when this bit is set. |
| locked_until_date | 9 | Controlled by `flags`; present when this bit is set. |
| auction_slug | 11 | Controlled by `flags`; present when this bit is set. |
| gifts_per_round | 11 | Controlled by `flags`; present when this bit is set. |
| auction_start_date | 11 | Controlled by `flags`; present when this bit is set. |
| upgrade_variants | 12 | Controlled by `flags`; present when this bit is set. |
| background | 13 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import StarGift
```

Public access: `miniproto.raw.types.StarGift`.

## Result family

[`StarGift`](/reference/telegram/types/results/star-gift/)

## Relationships

- Result family: [`StarGift`](/reference/telegram/types/results/star-gift/)
- Related constructors: [`starGiftUnique`](/reference/telegram/types/base/star-gift-unique/)
- Accepted by: [`chatThemeUniqueGift`](/reference/telegram/types/base/chat-theme-unique-gift/), [`messageActionStarGift`](/reference/telegram/types/base/message-action-star-gift/), [`messageActionStarGiftOnchainOffer`](/reference/telegram/types/base/message-action-star-gift-onchain-offer/), [`messageActionStarGiftPurchaseOffer`](/reference/telegram/types/base/message-action-star-gift-purchase-offer/), [`messageActionStarGiftPurchaseOfferDeclined`](/reference/telegram/types/base/message-action-star-gift-purchase-offer-declined/), [`messageActionStarGiftUnique`](/reference/telegram/types/base/message-action-star-gift-unique/), [`payments.resaleStarGifts`](/reference/telegram/types/payments/resale-star-gifts/), [`payments.starGiftAuctionState`](/reference/telegram/types/payments/star-gift-auction-state/), [`payments.starGifts`](/reference/telegram/types/payments/star-gifts/), [`payments.uniqueStarGift`](/reference/telegram/types/payments/unique-star-gift/), [`savedStarGift`](/reference/telegram/types/base/saved-star-gift/), [`shareThemeGift`](/reference/telegram/types/base/share-theme-gift/), [`starGiftActiveAuctionState`](/reference/telegram/types/base/star-gift-active-auction-state/), [`starsTransaction`](/reference/telegram/types/base/stars-transaction/), [`wallet.nftItem`](/reference/telegram/types/wallet/nft-item/), [`webPageAttributeStarGiftAuction`](/reference/telegram/types/base/web-page-attribute-star-gift-auction/), [`webPageAttributeUniqueStarGift`](/reference/telegram/types/base/web-page-attribute-unique-star-gift/)

[Schema sources](/reference/telegram/#provenance)
