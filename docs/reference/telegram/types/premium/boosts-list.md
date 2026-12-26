---
title: "premium.boostsList"
description: "Telegram type premium.boostsList returning premium.BoostsList."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "premium.boostsList"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "premium"
layer: 238
schema_source: "tdlib"
constructor_id: "0x86f8613c"
---

## Signature

```tl
premium.boostsList#86f8613c flags:# count:int boosts:Vector<Boost> next_offset:flags.0?string users:Vector<User> = premium.BoostsList;
```

## Result type

`premium.BoostsList`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| count | int | — | — |  |
| boosts | Vector<Boost> | — | — |  |
| next_offset | flags.0?string | flags.0 | — |  |
| users | Vector<User> | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| next_offset | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import PremiumBoostsList
```

Public access: `miniproto.raw.types.PremiumBoostsList`.

## Result family

[`premium.BoostsList`](/reference/telegram/types/results/premium-boosts-list/)

## Relationships

- Result family: [`premium.BoostsList`](/reference/telegram/types/results/premium-boosts-list/)
- Returned by: [`premium.getBoostsList()`](/reference/telegram/functions/premium/get-boosts-list/), [`premium.getUserBoosts()`](/reference/telegram/functions/premium/get-user-boosts/)

[Schema sources](/reference/telegram/#provenance)
