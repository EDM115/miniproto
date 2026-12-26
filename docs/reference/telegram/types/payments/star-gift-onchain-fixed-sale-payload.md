---
title: "payments.starGiftOnchainFixedSalePayload"
description: "Telegram type payments.starGiftOnchainFixedSalePayload returning payments.StarGiftOnchainSalePayload."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "payments.starGiftOnchainFixedSalePayload"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "payments"
layer: 238
schema_source: "tdlib"
constructor_id: "0x82f9c2b7"
---

## Signature

```tl
payments.starGiftOnchainFixedSalePayload#82f9c2b7 flags:# sale_address:string messages:Vector<payments.StarGiftOnchainOfferTxMessage> gasless_messages:flags.0?Vector<payments.StarGiftOnchainOfferTxMessage> = payments.StarGiftOnchainSalePayload;
```

## Result type

`payments.StarGiftOnchainSalePayload`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| sale_address | string | — | — |  |
| messages | Vector<payments.StarGiftOnchainOfferTxMessage> | — | — |  |
| gasless_messages | flags.0?Vector<payments.StarGiftOnchainOfferTxMessage> | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| gasless_messages | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import PaymentsStarGiftOnchainFixedSalePayload
```

Public access: `miniproto.raw.types.PaymentsStarGiftOnchainFixedSalePayload`.

## Result family

[`payments.StarGiftOnchainSalePayload`](/reference/telegram/types/results/payments-star-gift-onchain-sale-payload/)

## Relationships

- Result family: [`payments.StarGiftOnchainSalePayload`](/reference/telegram/types/results/payments-star-gift-onchain-sale-payload/)
- Related constructors: [`payments.starGiftOnchainSalePayload`](/reference/telegram/types/payments/star-gift-onchain-sale-payload/)
- Returned by: [`payments.buyStarGiftOnchain()`](/reference/telegram/functions/payments/buy-star-gift-onchain/), [`payments.cancelStarGiftOnchainSale()`](/reference/telegram/functions/payments/cancel-star-gift-onchain-sale/), [`payments.updateStarGiftOnchainPrice()`](/reference/telegram/functions/payments/update-star-gift-onchain-price/)

[Schema sources](/reference/telegram/#provenance)
