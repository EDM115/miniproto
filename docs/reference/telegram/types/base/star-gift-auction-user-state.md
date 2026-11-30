---
title: "starGiftAuctionUserState"
description: "Telegram type starGiftAuctionUserState returning StarGiftAuctionUserState."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "starGiftAuctionUserState"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x2eeed1c4"
---

## Signature

```tl
starGiftAuctionUserState#2eeed1c4 flags:# returned:flags.1?true bid_amount:flags.0?long bid_date:flags.0?int min_bid_amount:flags.0?long bid_peer:flags.0?Peer acquired_count:int = StarGiftAuctionUserState;
```

## Result type

`StarGiftAuctionUserState`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| returned | flags.1?true | flags.1 | — |  |
| bid_amount | flags.0?long | flags.0 | — |  |
| bid_date | flags.0?int | flags.0 | — |  |
| min_bid_amount | flags.0?long | flags.0 | — |  |
| bid_peer | flags.0?Peer | flags.0 | — |  |
| acquired_count | int | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| returned | 1 | Controlled by `flags`; present when this bit is set. |
| bid_amount | 0 | Controlled by `flags`; present when this bit is set. |
| bid_date | 0 | Controlled by `flags`; present when this bit is set. |
| min_bid_amount | 0 | Controlled by `flags`; present when this bit is set. |
| bid_peer | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import StarGiftAuctionUserState
```

Public access: `miniproto.raw.types.StarGiftAuctionUserState`.

## Result family

[`StarGiftAuctionUserState`](/reference/telegram/types/results/star-gift-auction-user-state/)

## Relationships

- Result family: [`StarGiftAuctionUserState`](/reference/telegram/types/results/star-gift-auction-user-state/)
- Accepted by: [`payments.starGiftAuctionState`](/reference/telegram/types/payments/star-gift-auction-state/), [`starGiftActiveAuctionState`](/reference/telegram/types/base/star-gift-active-auction-state/), [`updateStarGiftAuctionUserState`](/reference/telegram/types/base/update-star-gift-auction-user-state/)

[Schema sources](/reference/telegram/#provenance)
