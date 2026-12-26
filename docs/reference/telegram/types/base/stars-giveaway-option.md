---
title: "starsGiveawayOption"
description: "Telegram type starsGiveawayOption returning StarsGiveawayOption."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "starsGiveawayOption"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x94ce852a"
---

## Signature

```tl
starsGiveawayOption#94ce852a flags:# extended:flags.0?true default:flags.1?true stars:long yearly_boosts:int store_product:flags.2?string currency:string amount:long winners:Vector<StarsGiveawayWinnersOption> = StarsGiveawayOption;
```

## Result type

`StarsGiveawayOption`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| extended | flags.0?true | flags.0 | — |  |
| default | flags.1?true | flags.1 | — |  |
| stars | long | — | — |  |
| yearly_boosts | int | — | — |  |
| store_product | flags.2?string | flags.2 | — |  |
| currency | string | — | — |  |
| amount | long | — | — |  |
| winners | Vector<StarsGiveawayWinnersOption> | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| extended | 0 | Controlled by `flags`; present when this bit is set. |
| default | 1 | Controlled by `flags`; present when this bit is set. |
| store_product | 2 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import StarsGiveawayOption
```

Public access: `miniproto.raw.types.StarsGiveawayOption`.

## Result family

[`StarsGiveawayOption`](/reference/telegram/types/results/stars-giveaway-option/)

## Relationships

- Result family: [`StarsGiveawayOption`](/reference/telegram/types/results/stars-giveaway-option/)
- Returned by: [`payments.getStarsGiveawayOptions()`](/reference/telegram/functions/payments/get-stars-giveaway-options/)

[Schema sources](/reference/telegram/#provenance)
