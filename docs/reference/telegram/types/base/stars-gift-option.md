---
title: "starsGiftOption"
description: "Telegram type starsGiftOption returning StarsGiftOption."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "starsGiftOption"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x5e0589f1"
---

## Signature

```tl
starsGiftOption#5e0589f1 flags:# extended:flags.1?true stars:long store_product:flags.0?string currency:string amount:long = StarsGiftOption;
```

## Result type

`StarsGiftOption`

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
from miniproto.raw.types import StarsGiftOption
```

Public access: `miniproto.raw.types.StarsGiftOption`.

## Result family

[`StarsGiftOption`](/reference/telegram/types/results/stars-gift-option/)

## Relationships

- Result family: [`StarsGiftOption`](/reference/telegram/types/results/stars-gift-option/)
- Returned by: [`payments.getStarsGiftOptions()`](/reference/telegram/functions/payments/get-stars-gift-options/)

[Schema sources](/reference/telegram/#provenance)
