---
title: "payments.bankCardData"
description: "Telegram type payments.bankCardData returning payments.BankCardData."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "payments.bankCardData"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "payments"
layer: 238
schema_source: "tdlib"
constructor_id: "0x3e24e573"
---

## Signature

```tl
payments.bankCardData#3e24e573 title:string open_urls:Vector<BankCardOpenUrl> = payments.BankCardData;
```

## Result type

`payments.BankCardData`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| title | string | — | — |  |
| open_urls | Vector<BankCardOpenUrl> | — | — |  |

## Python binding

```python
from miniproto.raw.types import PaymentsBankCardData
```

Public access: `miniproto.raw.types.PaymentsBankCardData`.

## Result family

[`payments.BankCardData`](/reference/telegram/types/results/payments-bank-card-data/)

## Relationships

- Result family: [`payments.BankCardData`](/reference/telegram/types/results/payments-bank-card-data/)
- Returned by: [`payments.getBankCardData()`](/reference/telegram/functions/payments/get-bank-card-data/)

[Schema sources](/reference/telegram/#provenance)
