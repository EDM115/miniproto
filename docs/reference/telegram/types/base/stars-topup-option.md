---
title: "starsTopupOption"
description: "Telegram type starsTopupOption returning StarsTopupOption."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "starsTopupOption"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x0bd915c0"
---

## Signature

```tl
starsTopupOption#0bd915c0 flags:# extended:flags.1?true stars:long store_product:flags.0?string currency:string amount:long = StarsTopupOption;
```

## Result type

`StarsTopupOption`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| extended | flags.1?true | flags.1 | — |  |
| stars | long | — | — |  |
| store_product | flags.0?string | flags.0 | — |  |
| currency | string | — | — |  |
| amount | long | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| extended | 1 | Controlled by `flags`; present when this bit is set. |
| store_product | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import StarsTopupOption
```

Public access: `miniproto.raw.types.StarsTopupOption`.

## Result family

[`StarsTopupOption`](/reference/telegram/types/results/stars-topup-option/)

## Relationships

- Result family: [`StarsTopupOption`](/reference/telegram/types/results/stars-topup-option/)
- Returned by: [`payments.getStarsTopupOptions()`](/reference/telegram/functions/payments/get-stars-topup-options/)

[Schema sources](/reference/telegram/#provenance)
