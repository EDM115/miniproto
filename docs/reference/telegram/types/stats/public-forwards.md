---
title: "stats.publicForwards"
description: "Telegram type stats.publicForwards returning stats.PublicForwards."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "stats.publicForwards"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "stats"
layer: 238
schema_source: "tdlib"
constructor_id: "0x93037e20"
---

## Signature

```tl
stats.publicForwards#93037e20 flags:# count:int forwards:Vector<PublicForward> next_offset:flags.0?string chats:Vector<Chat> users:Vector<User> = stats.PublicForwards;
```

## Result type

`stats.PublicForwards`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| count | int | — | — |  |
| forwards | Vector<PublicForward> | — | — |  |
| next_offset | flags.0?string | flags.0 | — |  |
| chats | Vector<Chat> | — | — |  |
| users | Vector<User> | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| next_offset | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import StatsPublicForwards
```

Public access: `miniproto.raw.types.StatsPublicForwards`.

## Result family

[`stats.PublicForwards`](/reference/telegram/types/results/stats-public-forwards/)

## Relationships

- Result family: [`stats.PublicForwards`](/reference/telegram/types/results/stats-public-forwards/)
- Returned by: [`stats.getMessagePublicForwards()`](/reference/telegram/functions/stats/get-message-public-forwards/), [`stats.getStoryPublicForwards()`](/reference/telegram/functions/stats/get-story-public-forwards/)

[Schema sources](/reference/telegram/#provenance)
