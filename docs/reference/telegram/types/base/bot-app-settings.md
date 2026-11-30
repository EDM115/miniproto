---
title: "botAppSettings"
description: "Telegram type botAppSettings returning BotAppSettings."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "botAppSettings"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0xc99b1950"
---

## Signature

```tl
botAppSettings#c99b1950 flags:# placeholder_path:flags.0?bytes background_color:flags.1?int background_dark_color:flags.2?int header_color:flags.3?int header_dark_color:flags.4?int = BotAppSettings;
```

## Result type

`BotAppSettings`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| placeholder_path | flags.0?bytes | flags.0 | — |  |
| background_color | flags.1?int | flags.1 | — |  |
| background_dark_color | flags.2?int | flags.2 | — |  |
| header_color | flags.3?int | flags.3 | — |  |
| header_dark_color | flags.4?int | flags.4 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| placeholder_path | 0 | Controlled by `flags`; present when this bit is set. |
| background_color | 1 | Controlled by `flags`; present when this bit is set. |
| background_dark_color | 2 | Controlled by `flags`; present when this bit is set. |
| header_color | 3 | Controlled by `flags`; present when this bit is set. |
| header_dark_color | 4 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import BotAppSettings
```

Public access: `miniproto.raw.types.BotAppSettings`.

## Result family

[`BotAppSettings`](/reference/telegram/types/results/bot-app-settings/)

## Relationships

- Result family: [`BotAppSettings`](/reference/telegram/types/results/bot-app-settings/)
- Accepted by: [`botInfo`](/reference/telegram/types/base/bot-info/)

[Schema sources](/reference/telegram/#provenance)
