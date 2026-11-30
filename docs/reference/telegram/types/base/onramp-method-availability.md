---
title: "onrampMethodAvailability"
description: "Telegram type onrampMethodAvailability returning OnrampMethodAvailability."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "onrampMethodAvailability"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x9ec8c6a8"
---

## Signature

```tl
onrampMethodAvailability#9ec8c6a8 flags:# available:flags.0?true payment_method:string = OnrampMethodAvailability;
```

## Result type

`OnrampMethodAvailability`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| available | flags.0?true | flags.0 | — |  |
| payment_method | string | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| available | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import OnrampMethodAvailability
```

Public access: `miniproto.raw.types.OnrampMethodAvailability`.

## Result family

[`OnrampMethodAvailability`](/reference/telegram/types/results/onramp-method-availability/)

## Relationships

- Result family: [`OnrampMethodAvailability`](/reference/telegram/types/results/onramp-method-availability/)
- Accepted by: [`onrampAvailability`](/reference/telegram/types/base/onramp-availability/)

[Schema sources](/reference/telegram/#provenance)
