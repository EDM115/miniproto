---
title: "payments.starGiftOnchainOfferTx"
description: "Telegram type payments.starGiftOnchainOfferTx returning payments.StarGiftOnchainOfferTx."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "payments.starGiftOnchainOfferTx"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "payments"
layer: 238
schema_source: "tdlib"
constructor_id: "0xfe5681cf"
---

## Signature

```tl
payments.starGiftOnchainOfferTx#fe5681cf flags:# offer_id:long offer_address:string expires_at:int message:payments.StarGiftOnchainOfferTxMessage gasless_message:flags.3?payments.StarGiftOnchainOfferTxMessage rent_budget:flags.0?long execution_allowance:flags.0?long forward_amount:flags.1?long fine:flags.2?long = payments.StarGiftOnchainOfferTx;
```

## Result type

`payments.StarGiftOnchainOfferTx`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| offer_id | long | — | — |  |
| offer_address | string | — | — |  |
| expires_at | int | — | — |  |
| message | payments.StarGiftOnchainOfferTxMessage | — | — |  |
| gasless_message | flags.3?payments.StarGiftOnchainOfferTxMessage | flags.3 | — |  |
| rent_budget | flags.0?long | flags.0 | — |  |
| execution_allowance | flags.0?long | flags.0 | — |  |
| forward_amount | flags.1?long | flags.1 | — |  |
| fine | flags.2?long | flags.2 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| gasless_message | 3 | Controlled by `flags`; present when this bit is set. |
| rent_budget | 0 | Controlled by `flags`; present when this bit is set. |
| execution_allowance | 0 | Controlled by `flags`; present when this bit is set. |
| forward_amount | 1 | Controlled by `flags`; present when this bit is set. |
| fine | 2 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import PaymentsStarGiftOnchainOfferTx
```

Public access: `miniproto.raw.types.PaymentsStarGiftOnchainOfferTx`.

## Result family

[`payments.StarGiftOnchainOfferTx`](/reference/telegram/types/results/payments-star-gift-onchain-offer-tx/)

## Relationships

- Result family: [`payments.StarGiftOnchainOfferTx`](/reference/telegram/types/results/payments-star-gift-onchain-offer-tx/)
- Returned by: [`payments.acceptStarGiftOnchainOffer()`](/reference/telegram/functions/payments/accept-star-gift-onchain-offer/), [`payments.cancelStarGiftOnchainOffer()`](/reference/telegram/functions/payments/cancel-star-gift-onchain-offer/), [`payments.sendStarGiftOnchainOffer()`](/reference/telegram/functions/payments/send-star-gift-onchain-offer/)

[Schema sources](/reference/telegram/#provenance)
