---
title: "payments.currencyRates"
description: "Telegram type payments.currencyRates returning payments.CurrencyRates."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "payments.currencyRates"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "payments"
layer: 238
schema_source: "tdlib"
constructor_id: "0xbbcce4c2"
---

## Signature

```tl
payments.currencyRates#bbcce4c2 rates:Vector<CurrencyRate> = payments.CurrencyRates;
```

## Result type

`payments.CurrencyRates`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| rates | Vector<CurrencyRate> | — | — |  |

## Python binding

```python
from miniproto.raw.types import PaymentsCurrencyRates
```

Public access: `miniproto.raw.types.PaymentsCurrencyRates`.

## Result family

[`payments.CurrencyRates`](/reference/telegram/types/results/payments-currency-rates/)

## Relationships

- Result family: [`payments.CurrencyRates`](/reference/telegram/types/results/payments-currency-rates/)
- Returned by: [`payments.getCurrencyRates()`](/reference/telegram/functions/payments/get-currency-rates/)

[Schema sources](/reference/telegram/#provenance)
