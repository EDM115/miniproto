---
title: "starGiftAuctionStateFinished"
description: "Telegram type starGiftAuctionStateFinished returning StarGiftAuctionState."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "starGiftAuctionStateFinished"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x972dabbf"
---

## Signature

```tl
starGiftAuctionStateFinished#972dabbf flags:# start_date:int end_date:int average_price:long listed_count:flags.0?int fragment_listed_count:flags.1?int fragment_listed_url:flags.1?string = StarGiftAuctionState;
```

## Result type

`StarGiftAuctionState`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| start_date | int | — | — |  |
| end_date | int | — | — |  |
| average_price | long | — | — |  |
| listed_count | flags.0?int | flags.0 | — |  |
| fragment_listed_count | flags.1?int | flags.1 | — |  |
| fragment_listed_url | flags.1?string | flags.1 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| listed_count | 0 | Controlled by `flags`; present when this bit is set. |
| fragment_listed_count | 1 | Controlled by `flags`; present when this bit is set. |
| fragment_listed_url | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import StarGiftAuctionStateFinished
```

Public access: `miniproto.raw.types.StarGiftAuctionStateFinished`.

## Result family

[`StarGiftAuctionState`](/reference/telegram/types/results/star-gift-auction-state/)

## Relationships

- Result family: [`StarGiftAuctionState`](/reference/telegram/types/results/star-gift-auction-state/)
- Related constructors: [`starGiftAuctionState`](/reference/telegram/types/base/star-gift-auction-state/), [`starGiftAuctionStateNotModified`](/reference/telegram/types/base/star-gift-auction-state-not-modified/)
- Accepted by: [`payments.starGiftAuctionState`](/reference/telegram/types/payments/star-gift-auction-state/), [`starGiftActiveAuctionState`](/reference/telegram/types/base/star-gift-active-auction-state/), [`updateStarGiftAuctionState`](/reference/telegram/types/base/update-star-gift-auction-state/)

[Schema sources](/reference/telegram/#provenance)
