---
title: "starGiftUnique"
description: "Telegram type starGiftUnique returning StarGift."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "starGiftUnique"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x87214192"
---

## Signature

```tl
starGiftUnique#87214192 flags:# require_premium:flags.6?true resale_ton_only:flags.7?true theme_available:flags.9?true burned:flags.14?true crafted:flags.15?true onchain_sale:flags.17?true fixed_sale:flags.19?true my_sale:flags.21?true offer_min_amount:flags.18?long fee_bps:flags.20?int id:long gift_id:long title:string slug:string num:int owner_id:flags.0?Peer owner_name:flags.1?string owner_address:flags.2?string attributes:Vector<StarGiftAttribute> availability_issued:int availability_total:int gift_address:flags.3?string resell_amount:flags.4?Vector<StarsAmount> released_by:flags.5?Peer value_amount:flags.8?long value_currency:flags.8?string value_usd_amount:flags.8?long theme_peer:flags.10?Peer peer_color:flags.11?PeerColor host_id:flags.12?Peer offer_min_stars:flags.13?int craft_chance_permille:flags.16?int = StarGift;
```

## Result type

`StarGift`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| require_premium | flags.6?true | flags.6 | — |  |
| resale_ton_only | flags.7?true | flags.7 | — |  |
| theme_available | flags.9?true | flags.9 | — |  |
| burned | flags.14?true | flags.14 | — |  |
| crafted | flags.15?true | flags.15 | — |  |
| onchain_sale | flags.17?true | flags.17 | — |  |
| fixed_sale | flags.19?true | flags.19 | — |  |
| my_sale | flags.21?true | flags.21 | — |  |
| offer_min_amount | flags.18?long | flags.18 | — |  |
| fee_bps | flags.20?int | flags.20 | — |  |
| id | long | — | — |  |
| gift_id | long | — | — |  |
| title | string | — | — |  |
| slug | string | — | — |  |
| num | int | — | — |  |
| owner_id | flags.0?Peer | flags.0 | — |  |
| owner_name | flags.1?string | flags.1 | — |  |
| owner_address | flags.2?string | flags.2 | — |  |
| attributes | Vector<StarGiftAttribute> | — | — |  |
| availability_issued | int | — | — |  |
| availability_total | int | — | — |  |
| gift_address | flags.3?string | flags.3 | — |  |
| resell_amount | flags.4?Vector<StarsAmount> | flags.4 | — |  |
| released_by | flags.5?Peer | flags.5 | — |  |
| value_amount | flags.8?long | flags.8 | — |  |
| value_currency | flags.8?string | flags.8 | — |  |
| value_usd_amount | flags.8?long | flags.8 | — |  |
| theme_peer | flags.10?Peer | flags.10 | — |  |
| peer_color | flags.11?PeerColor | flags.11 | — |  |
| host_id | flags.12?Peer | flags.12 | — |  |
| offer_min_stars | flags.13?int | flags.13 | — |  |
| craft_chance_permille | flags.16?int | flags.16 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| require_premium | 6 | Controlled by `flags`; present when this bit is set. |
| resale_ton_only | 7 | Controlled by `flags`; present when this bit is set. |
| theme_available | 9 | Controlled by `flags`; present when this bit is set. |
| burned | 14 | Controlled by `flags`; present when this bit is set. |
| crafted | 15 | Controlled by `flags`; present when this bit is set. |
| onchain_sale | 17 | Controlled by `flags`; present when this bit is set. |
| fixed_sale | 19 | Controlled by `flags`; present when this bit is set. |
| my_sale | 21 | Controlled by `flags`; present when this bit is set. |
| offer_min_amount | 18 | Controlled by `flags`; present when this bit is set. |
| fee_bps | 20 | Controlled by `flags`; present when this bit is set. |
| owner_id | 0 | Controlled by `flags`; present when this bit is set. |
| owner_name | 1 | Controlled by `flags`; present when this bit is set. |
| owner_address | 2 | Controlled by `flags`; present when this bit is set. |
| gift_address | 3 | Controlled by `flags`; present when this bit is set. |
| resell_amount | 4 | Controlled by `flags`; present when this bit is set. |
| released_by | 5 | Controlled by `flags`; present when this bit is set. |
| value_amount | 8 | Controlled by `flags`; present when this bit is set. |
| value_currency | 8 | Controlled by `flags`; present when this bit is set. |
| value_usd_amount | 8 | Controlled by `flags`; present when this bit is set. |
| theme_peer | 10 | Controlled by `flags`; present when this bit is set. |
| peer_color | 11 | Controlled by `flags`; present when this bit is set. |
| host_id | 12 | Controlled by `flags`; present when this bit is set. |
| offer_min_stars | 13 | Controlled by `flags`; present when this bit is set. |
| craft_chance_permille | 16 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import StarGiftUnique
```

Public access: `miniproto.raw.types.StarGiftUnique`.

## Result family

[`StarGift`](/reference/telegram/types/results/star-gift/)

## Relationships

- Result family: [`StarGift`](/reference/telegram/types/results/star-gift/)
- Related constructors: [`starGift`](/reference/telegram/types/base/star-gift/)
- Accepted by: [`chatThemeUniqueGift`](/reference/telegram/types/base/chat-theme-unique-gift/), [`messageActionStarGift`](/reference/telegram/types/base/message-action-star-gift/), [`messageActionStarGiftOnchainOffer`](/reference/telegram/types/base/message-action-star-gift-onchain-offer/), [`messageActionStarGiftPurchaseOffer`](/reference/telegram/types/base/message-action-star-gift-purchase-offer/), [`messageActionStarGiftPurchaseOfferDeclined`](/reference/telegram/types/base/message-action-star-gift-purchase-offer-declined/), [`messageActionStarGiftUnique`](/reference/telegram/types/base/message-action-star-gift-unique/), [`payments.resaleStarGifts`](/reference/telegram/types/payments/resale-star-gifts/), [`payments.starGiftAuctionState`](/reference/telegram/types/payments/star-gift-auction-state/), [`payments.starGifts`](/reference/telegram/types/payments/star-gifts/), [`payments.uniqueStarGift`](/reference/telegram/types/payments/unique-star-gift/), [`savedStarGift`](/reference/telegram/types/base/saved-star-gift/), [`shareThemeGift`](/reference/telegram/types/base/share-theme-gift/), [`starGiftActiveAuctionState`](/reference/telegram/types/base/star-gift-active-auction-state/), [`starsTransaction`](/reference/telegram/types/base/stars-transaction/), [`wallet.nftItem`](/reference/telegram/types/wallet/nft-item/), [`webPageAttributeStarGiftAuction`](/reference/telegram/types/base/web-page-attribute-star-gift-auction/), [`webPageAttributeUniqueStarGift`](/reference/telegram/types/base/web-page-attribute-unique-star-gift/)

[Schema sources](/reference/telegram/#provenance)
