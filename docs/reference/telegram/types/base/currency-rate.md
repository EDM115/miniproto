---
title: "currencyRate"
description: "Telegram type currencyRate returning CurrencyRate."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "currencyRate"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x30d9743c"
---

## Signature

```tl
currencyRate#30d9743c currency:string rate:double = CurrencyRate;
```

## Result type

`CurrencyRate`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| currency | string | — | — |  |
| rate | double | — | — |  |

## Python binding

```python
from miniproto.raw.types import CurrencyRate
```

Public access: `miniproto.raw.types.CurrencyRate`.

## Result family

[`CurrencyRate`](/reference/telegram/types/results/currency-rate/)

## Relationships

- Result family: [`CurrencyRate`](/reference/telegram/types/results/currency-rate/)
- Accepted by: [`payments.currencyRates`](/reference/telegram/types/payments/currency-rates/)

[Schema sources](/reference/telegram/#provenance)
