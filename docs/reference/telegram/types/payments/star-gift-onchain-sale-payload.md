---
title: "payments.starGiftOnchainSalePayload"
description: "Telegram type payments.starGiftOnchainSalePayload returning payments.StarGiftOnchainSalePayload."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "payments.starGiftOnchainSalePayload"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "payments"
layer: 238
schema_source: "tdlib"
constructor_id: "0x3d1356f0"
---

## Signature

```tl
payments.starGiftOnchainSalePayload#3d1356f0 flags:# gasless_available:flags.0?true nft_address:string amount:long payload:bytes = payments.StarGiftOnchainSalePayload;
```

## Result type

`payments.StarGiftOnchainSalePayload`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| gasless_available | flags.0?true | flags.0 | — |  |
| nft_address | string | — | — |  |
| amount | long | — | — |  |
| payload | bytes | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| gasless_available | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import PaymentsStarGiftOnchainSalePayload
```

Public access: `miniproto.raw.types.PaymentsStarGiftOnchainSalePayload`.

## Result family

[`payments.StarGiftOnchainSalePayload`](/reference/telegram/types/results/payments-star-gift-onchain-sale-payload/)

## Relationships

- Result family: [`payments.StarGiftOnchainSalePayload`](/reference/telegram/types/results/payments-star-gift-onchain-sale-payload/)
- Related constructors: [`payments.starGiftOnchainFixedSalePayload`](/reference/telegram/types/payments/star-gift-onchain-fixed-sale-payload/)
- Returned by: [`payments.buyStarGiftOnchain()`](/reference/telegram/functions/payments/buy-star-gift-onchain/), [`payments.cancelStarGiftOnchainSale()`](/reference/telegram/functions/payments/cancel-star-gift-onchain-sale/), [`payments.updateStarGiftOnchainPrice()`](/reference/telegram/functions/payments/update-star-gift-onchain-price/)

[Schema sources](/reference/telegram/#provenance)
