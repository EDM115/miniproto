---
title: "onrampQuote"
description: "Telegram type onrampQuote returning OnrampQuote."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "onrampQuote"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x7a8011e9"
---

## Signature

```tl
onrampQuote#7a8011e9 base_currency:string base_amount:string crypto_currency:string crypto_amount:string crypto_price:string fee_amount:string extra_fee_amount:string network_fee_amount:string total_amount:string payment_method:string expires_date:int = OnrampQuote;
```

## Result type

`OnrampQuote`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| base_currency | string | — | — |  |
| base_amount | string | — | — |  |
| crypto_currency | string | — | — |  |
| crypto_amount | string | — | — |  |
| crypto_price | string | — | — |  |
| fee_amount | string | — | — |  |
| extra_fee_amount | string | — | — |  |
| network_fee_amount | string | — | — |  |
| total_amount | string | — | — |  |
| payment_method | string | — | — |  |
| expires_date | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import OnrampQuote
```

Public access: `miniproto.raw.types.OnrampQuote`.

## Result family

[`OnrampQuote`](/reference/telegram/types/results/onramp-quote/)

## Relationships

- Result family: [`OnrampQuote`](/reference/telegram/types/results/onramp-quote/)
- Returned by: [`payments.getOnrampQuote()`](/reference/telegram/functions/payments/get-onramp-quote/)

[Schema sources](/reference/telegram/#provenance)
