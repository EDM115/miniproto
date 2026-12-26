---
title: "payments.starGiftDepositPayload"
description: "Telegram type payments.starGiftDepositPayload returning payments.StarGiftDepositPayload."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "payments.starGiftDepositPayload"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "payments"
layer: 238
schema_source: "tdlib"
constructor_id: "0x725bb4eb"
---

## Signature

```tl
payments.starGiftDepositPayload#725bb4eb nft_address:string payload:bytes amount:long = payments.StarGiftDepositPayload;
```

## Result type

`payments.StarGiftDepositPayload`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| nft_address | string | — | — |  |
| payload | bytes | — | — |  |
| amount | long | — | — |  |

## Python binding

```python
from miniproto.raw.types import PaymentsStarGiftDepositPayload
```

Public access: `miniproto.raw.types.PaymentsStarGiftDepositPayload`.

## Result family

[`payments.StarGiftDepositPayload`](/reference/telegram/types/results/payments-star-gift-deposit-payload/)

## Relationships

- Result family: [`payments.StarGiftDepositPayload`](/reference/telegram/types/results/payments-star-gift-deposit-payload/)
- Returned by: [`payments.depositStarGift()`](/reference/telegram/functions/payments/deposit-star-gift/)

[Schema sources](/reference/telegram/#provenance)
