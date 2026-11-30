---
title: "starGiftAuctionAcquiredGift"
description: "Telegram type starGiftAuctionAcquiredGift returning StarGiftAuctionAcquiredGift."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "starGiftAuctionAcquiredGift"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x42b00348"
---

## Signature

```tl
starGiftAuctionAcquiredGift#42b00348 flags:# name_hidden:flags.0?true peer:Peer date:int bid_amount:long round:int pos:int message:flags.1?TextWithEntities gift_num:flags.2?int = StarGiftAuctionAcquiredGift;
```

## Result type

`StarGiftAuctionAcquiredGift`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| name_hidden | flags.0?true | flags.0 | — |  |
| peer | Peer | — | — |  |
| date | int | — | — |  |
| bid_amount | long | — | — |  |
| round | int | — | — |  |
| pos | int | — | — |  |
| message | flags.1?TextWithEntities | flags.1 | — |  |
| gift_num | flags.2?int | flags.2 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| name_hidden | 0 | Controlled by `flags`; present when this bit is set. |
| message | 1 | Controlled by `flags`; present when this bit is set. |
| gift_num | 2 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import StarGiftAuctionAcquiredGift
```

Public access: `miniproto.raw.types.StarGiftAuctionAcquiredGift`.

## Result family

[`StarGiftAuctionAcquiredGift`](/reference/telegram/types/results/star-gift-auction-acquired-gift/)

## Relationships

- Result family: [`StarGiftAuctionAcquiredGift`](/reference/telegram/types/results/star-gift-auction-acquired-gift/)
- Accepted by: [`payments.starGiftAuctionAcquiredGifts`](/reference/telegram/types/payments/star-gift-auction-acquired-gifts/)

[Schema sources](/reference/telegram/#provenance)
