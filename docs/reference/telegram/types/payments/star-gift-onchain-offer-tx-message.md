---
title: "payments.starGiftOnchainOfferTxMessage"
description: "Telegram type payments.starGiftOnchainOfferTxMessage returning payments.StarGiftOnchainOfferTxMessage."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "payments.starGiftOnchainOfferTxMessage"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "payments"
layer: 234
schema_source: "tdlib"
constructor_id: "0x889c8615"
---

## Signature

```tl
payments.starGiftOnchainOfferTxMessage#889c8615 flags:# destination:string value:long mode:int body:bytes init_state:flags.0?payments.StarGiftOnchainOfferTxInitState = payments.StarGiftOnchainOfferTxMessage;
```

## Result type

`payments.StarGiftOnchainOfferTxMessage`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| destination | string | — | — |  |
| value | long | — | — |  |
| mode | int | — | — |  |
| body | bytes | — | — |  |
| init_state | flags.0?payments.StarGiftOnchainOfferTxInitState | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| init_state | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import PaymentsStarGiftOnchainOfferTxMessage
```

Public access: `miniproto.raw.types.PaymentsStarGiftOnchainOfferTxMessage`.

## Result family

[`payments.StarGiftOnchainOfferTxMessage`](/reference/telegram/types/results/payments-star-gift-onchain-offer-tx-message/)

## Relationships

- Result family: [`payments.StarGiftOnchainOfferTxMessage`](/reference/telegram/types/results/payments-star-gift-onchain-offer-tx-message/)
- Accepted by: [`payments.starGiftOnchainFixedSalePayload`](/reference/telegram/types/payments/star-gift-onchain-fixed-sale-payload/), [`payments.starGiftOnchainOfferTx`](/reference/telegram/types/payments/star-gift-onchain-offer-tx/)

[Schema sources](/reference/telegram/#provenance)
