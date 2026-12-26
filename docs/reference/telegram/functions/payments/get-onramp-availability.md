---
title: "payments.getOnrampAvailability"
description: "Telegram function payments.getOnrampAvailability() returning OnrampAvailability."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "payments.getOnrampAvailability"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "payments"
layer: 238
schema_source: "tdlib"
constructor_id: "0x2ec29951"
---

## Signature

```tl
payments.getOnrampAvailability#2ec29951 flags:# provider:string crypto_currency:string base_currency:flags.0?string = OnrampAvailability;
```

## Result type

`OnrampAvailability`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| provider | string | — | — |  |
| crypto_currency | string | — | — |  |
| base_currency | flags.0?string | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| base_currency | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.functions import PaymentsGetOnrampAvailability
```

Public access: `miniproto.raw.functions.PaymentsGetOnrampAvailability`.

## Result family

[`OnrampAvailability`](/reference/telegram/types/results/onramp-availability/)

## RPC errors

No RPC errors are mapped to this method by the pinned error database.

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`OnrampAvailability`](/reference/telegram/types/results/onramp-availability/)
Known selected constructors: [`onrampAvailability`](/reference/telegram/types/base/onramp-availability/)

[Schema sources](/reference/telegram/#provenance)
