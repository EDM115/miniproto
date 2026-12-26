---
title: "payments.checkCanSendGiftResultFail"
description: "Telegram type payments.checkCanSendGiftResultFail returning payments.CheckCanSendGiftResult."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "payments.checkCanSendGiftResultFail"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "payments"
layer: 238
schema_source: "tdlib"
constructor_id: "0xd5e58274"
---

## Signature

```tl
payments.checkCanSendGiftResultFail#d5e58274 reason:TextWithEntities = payments.CheckCanSendGiftResult;
```

## Result type

`payments.CheckCanSendGiftResult`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| reason | TextWithEntities | — | — |  |

## Python binding

```python
from miniproto.raw.types import PaymentsCheckCanSendGiftResultFail
```

Public access: `miniproto.raw.types.PaymentsCheckCanSendGiftResultFail`.

## Result family

[`payments.CheckCanSendGiftResult`](/reference/telegram/types/results/payments-check-can-send-gift-result/)

## Relationships

- Result family: [`payments.CheckCanSendGiftResult`](/reference/telegram/types/results/payments-check-can-send-gift-result/)
- Related constructors: [`payments.checkCanSendGiftResultOk`](/reference/telegram/types/payments/check-can-send-gift-result-ok/)
- Returned by: [`payments.checkCanSendGift()`](/reference/telegram/functions/payments/check-can-send-gift/)

[Schema sources](/reference/telegram/#provenance)
