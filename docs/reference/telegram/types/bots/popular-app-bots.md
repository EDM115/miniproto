---
title: "bots.popularAppBots"
description: "Telegram type bots.popularAppBots returning bots.PopularAppBots."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "bots.popularAppBots"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "bots"
layer: 238
schema_source: "tdlib"
constructor_id: "0x1991b13b"
---

## Signature

```tl
bots.popularAppBots#1991b13b flags:# next_offset:flags.0?string users:Vector<User> = bots.PopularAppBots;
```

## Result type

`bots.PopularAppBots`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| next_offset | flags.0?string | flags.0 | — |  |
| users | Vector<User> | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| next_offset | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import BotsPopularAppBots
```

Public access: `miniproto.raw.types.BotsPopularAppBots`.

## Result family

[`bots.PopularAppBots`](/reference/telegram/types/results/bots-popular-app-bots/)

## Relationships

- Result family: [`bots.PopularAppBots`](/reference/telegram/types/results/bots-popular-app-bots/)
- Returned by: [`bots.getPopularAppBots()`](/reference/telegram/functions/bots/get-popular-app-bots/)

[Schema sources](/reference/telegram/#provenance)
