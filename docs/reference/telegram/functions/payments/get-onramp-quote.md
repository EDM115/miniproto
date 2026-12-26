---
title: "payments.getOnrampQuote"
description: "Telegram function payments.getOnrampQuote() returning OnrampQuote."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "payments.getOnrampQuote"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "payments"
layer: 238
schema_source: "tdlib"
constructor_id: "0xe06645fa"
---

## Signature

```tl
payments.getOnrampQuote#e06645fa flags:# provider:string crypto_currency:string base_currency:string base_amount:flags.0?string crypto_amount:flags.1?string payment_method:flags.2?string = OnrampQuote;
```

## Result type

`OnrampQuote`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| provider | string | — | — |  |
| crypto_currency | string | — | — |  |
| base_currency | string | — | — |  |
| base_amount | flags.0?string | flags.0 | — |  |
| crypto_amount | flags.1?string | flags.1 | — |  |
| payment_method | flags.2?string | flags.2 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| base_amount | 0 | Controlled by `flags`; present when this bit is set. |
| crypto_amount | 1 | Controlled by `flags`; present when this bit is set. |
| payment_method | 2 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.functions import PaymentsGetOnrampQuote
```

Public access: `miniproto.raw.functions.PaymentsGetOnrampQuote`.

## Result family

[`OnrampQuote`](/reference/telegram/types/results/onramp-quote/)

## RPC errors

No RPC errors are mapped to this method by the pinned error database.

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`OnrampQuote`](/reference/telegram/types/results/onramp-quote/)
Known selected constructors: [`onrampQuote`](/reference/telegram/types/base/onramp-quote/)

[Schema sources](/reference/telegram/#provenance)
