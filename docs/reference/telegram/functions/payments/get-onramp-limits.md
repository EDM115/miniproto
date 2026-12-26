---
title: "payments.getOnrampLimits"
description: "Telegram function payments.getOnrampLimits() returning OnrampLimits."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "payments.getOnrampLimits"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "payments"
layer: 238
schema_source: "tdlib"
constructor_id: "0x80e851fd"
---

## Signature

```tl
payments.getOnrampLimits#80e851fd flags:# provider:string crypto_currency:string base_currency:string payment_method:flags.0?string = OnrampLimits;
```

## Result type

`OnrampLimits`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| provider | string | — | — |  |
| crypto_currency | string | — | — |  |
| base_currency | string | — | — |  |
| payment_method | flags.0?string | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| payment_method | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.functions import PaymentsGetOnrampLimits
```

Public access: `miniproto.raw.functions.PaymentsGetOnrampLimits`.

## Result family

[`OnrampLimits`](/reference/telegram/types/results/onramp-limits/)

## RPC errors

No RPC errors are mapped to this method by the pinned error database.

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`OnrampLimits`](/reference/telegram/types/results/onramp-limits/)
Known selected constructors: [`onrampLimits`](/reference/telegram/types/base/onramp-limits/)

[Schema sources](/reference/telegram/#provenance)
