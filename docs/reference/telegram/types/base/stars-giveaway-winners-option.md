---
title: "starsGiveawayWinnersOption"
description: "Telegram type starsGiveawayWinnersOption returning StarsGiveawayWinnersOption."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "starsGiveawayWinnersOption"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x54236209"
---

## Signature

```tl
starsGiveawayWinnersOption#54236209 flags:# default:flags.0?true users:int per_user_stars:long = StarsGiveawayWinnersOption;
```

## Result type

`StarsGiveawayWinnersOption`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| default | flags.0?true | flags.0 | — |  |
| users | int | — | — |  |
| per_user_stars | long | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| default | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import StarsGiveawayWinnersOption
```

Public access: `miniproto.raw.types.StarsGiveawayWinnersOption`.

## Result family

[`StarsGiveawayWinnersOption`](/reference/telegram/types/results/stars-giveaway-winners-option/)

## Relationships

- Result family: [`StarsGiveawayWinnersOption`](/reference/telegram/types/results/stars-giveaway-winners-option/)
- Accepted by: [`starsGiveawayOption`](/reference/telegram/types/base/stars-giveaway-option/)

[Schema sources](/reference/telegram/#provenance)
