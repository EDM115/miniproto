---
title: "myBoost"
description: "Telegram type myBoost returning MyBoost."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "myBoost"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0xc448415c"
---

## Signature

```tl
myBoost#c448415c flags:# slot:int peer:flags.0?Peer date:int expires:int cooldown_until_date:flags.1?int = MyBoost;
```

## Result type

`MyBoost`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| slot | int | — | — |  |
| peer | flags.0?Peer | flags.0 | — |  |
| date | int | — | — |  |
| expires | int | — | — |  |
| cooldown_until_date | flags.1?int | flags.1 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| peer | 0 | Controlled by `flags`; present when this bit is set. |
| cooldown_until_date | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import MyBoost
```

Public access: `miniproto.raw.types.MyBoost`.

## Result family

[`MyBoost`](/reference/telegram/types/results/my-boost/)

## Relationships

- Result family: [`MyBoost`](/reference/telegram/types/results/my-boost/)
- Accepted by: [`premium.myBoosts`](/reference/telegram/types/premium/my-boosts/)

[Schema sources](/reference/telegram/#provenance)
