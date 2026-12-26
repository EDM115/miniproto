---
title: "onrampAvailability"
description: "Telegram type onrampAvailability returning OnrampAvailability."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "onrampAvailability"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0xf9c84973"
---

## Signature

```tl
onrampAvailability#f9c84973 flags:# allowed:flags.0?true buy_allowed:flags.1?true country_code:string state:flags.2?string methods:Vector<OnrampMethodAvailability> = OnrampAvailability;
```

## Result type

`OnrampAvailability`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| allowed | flags.0?true | flags.0 | — |  |
| buy_allowed | flags.1?true | flags.1 | — |  |
| country_code | string | — | — |  |
| state | flags.2?string | flags.2 | — |  |
| methods | Vector<OnrampMethodAvailability> | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| allowed | 0 | Controlled by `flags`; present when this bit is set. |
| buy_allowed | 1 | Controlled by `flags`; present when this bit is set. |
| state | 2 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import OnrampAvailability
```

Public access: `miniproto.raw.types.OnrampAvailability`.

## Result family

[`OnrampAvailability`](/reference/telegram/types/results/onramp-availability/)

## Relationships

- Result family: [`OnrampAvailability`](/reference/telegram/types/results/onramp-availability/)
- Returned by: [`payments.getOnrampAvailability()`](/reference/telegram/functions/payments/get-onramp-availability/)

[Schema sources](/reference/telegram/#provenance)
