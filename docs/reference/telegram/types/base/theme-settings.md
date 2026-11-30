---
title: "themeSettings"
description: "Telegram type themeSettings returning ThemeSettings."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "themeSettings"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0xfa58b6d4"
---

## Signature

```tl
themeSettings#fa58b6d4 flags:# message_colors_animated:flags.2?true base_theme:BaseTheme accent_color:int outbox_accent_color:flags.3?int message_colors:flags.0?Vector<int> wallpaper:flags.1?WallPaper = ThemeSettings;
```

## Result type

`ThemeSettings`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| message_colors_animated | flags.2?true | flags.2 | — |  |
| base_theme | BaseTheme | — | — |  |
| accent_color | int | — | — |  |
| outbox_accent_color | flags.3?int | flags.3 | — |  |
| message_colors | flags.0?Vector<int> | flags.0 | — |  |
| wallpaper | flags.1?WallPaper | flags.1 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| message_colors_animated | 2 | Controlled by `flags`; present when this bit is set. |
| outbox_accent_color | 3 | Controlled by `flags`; present when this bit is set. |
| message_colors | 0 | Controlled by `flags`; present when this bit is set. |
| wallpaper | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import ThemeSettings
```

Public access: `miniproto.raw.types.ThemeSettings`.

## Result family

[`ThemeSettings`](/reference/telegram/types/results/theme-settings/)

## Relationships

- Result family: [`ThemeSettings`](/reference/telegram/types/results/theme-settings/)
- Accepted by: [`chatThemeUniqueGift`](/reference/telegram/types/base/chat-theme-unique-gift/), [`theme`](/reference/telegram/types/base/theme/), [`webPageAttributeTheme`](/reference/telegram/types/base/web-page-attribute-theme/)

[Schema sources](/reference/telegram/#provenance)
