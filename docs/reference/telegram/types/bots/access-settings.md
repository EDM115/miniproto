---
title: "bots.accessSettings"
description: "Telegram type bots.accessSettings returning bots.AccessSettings."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "bots.accessSettings"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "bots"
layer: 238
schema_source: "tdlib"
constructor_id: "0xdd1fbf93"
---

## Signature

```tl
bots.accessSettings#dd1fbf93 flags:# restricted:flags.0?true add_users:flags.1?Vector<User> = bots.AccessSettings;
```

## Result type

`bots.AccessSettings`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| restricted | flags.0?true | flags.0 | — |  |
| add_users | flags.1?Vector<User> | flags.1 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| restricted | 0 | Controlled by `flags`; present when this bit is set. |
| add_users | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import BotsAccessSettings
```

Public access: `miniproto.raw.types.BotsAccessSettings`.

## Result family

[`bots.AccessSettings`](/reference/telegram/types/results/bots-access-settings/)

## Relationships

- Result family: [`bots.AccessSettings`](/reference/telegram/types/results/bots-access-settings/)
- Returned by: [`bots.getAccessSettings()`](/reference/telegram/functions/bots/get-access-settings/)

[Schema sources](/reference/telegram/#provenance)
