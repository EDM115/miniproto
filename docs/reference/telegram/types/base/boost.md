---
title: "boost"
description: "Telegram type boost returning Boost."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "boost"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x4b3e14d6"
---

## Signature

```tl
boost#4b3e14d6 flags:# gift:flags.1?true giveaway:flags.2?true unclaimed:flags.3?true id:string user_id:flags.0?long giveaway_msg_id:flags.2?int date:int expires:int used_gift_slug:flags.4?string multiplier:flags.5?int stars:flags.6?long = Boost;
```

## Result type

`Boost`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| gift | flags.1?true | flags.1 | — |  |
| giveaway | flags.2?true | flags.2 | — |  |
| unclaimed | flags.3?true | flags.3 | — |  |
| id | string | — | — |  |
| user_id | flags.0?long | flags.0 | — |  |
| giveaway_msg_id | flags.2?int | flags.2 | — |  |
| date | int | — | — |  |
| expires | int | — | — |  |
| used_gift_slug | flags.4?string | flags.4 | — |  |
| multiplier | flags.5?int | flags.5 | — |  |
| stars | flags.6?long | flags.6 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| gift | 1 | Controlled by `flags`; present when this bit is set. |
| giveaway | 2 | Controlled by `flags`; present when this bit is set. |
| unclaimed | 3 | Controlled by `flags`; present when this bit is set. |
| user_id | 0 | Controlled by `flags`; present when this bit is set. |
| giveaway_msg_id | 2 | Controlled by `flags`; present when this bit is set. |
| used_gift_slug | 4 | Controlled by `flags`; present when this bit is set. |
| multiplier | 5 | Controlled by `flags`; present when this bit is set. |
| stars | 6 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import Boost
```

Public access: `miniproto.raw.types.Boost`.

## Result family

[`Boost`](/reference/telegram/types/results/boost/)

## Relationships

- Result family: [`Boost`](/reference/telegram/types/results/boost/)
- Accepted by: [`premium.boostsList`](/reference/telegram/types/premium/boosts-list/), [`updateBotChatBoost`](/reference/telegram/types/base/update-bot-chat-boost/)

[Schema sources](/reference/telegram/#provenance)
