---
title: "inputThemeSettings"
description: "Telegram type inputThemeSettings returning InputThemeSettings."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "inputThemeSettings"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x8fde504f"
---

## Signature

```tl
inputThemeSettings#8fde504f flags:# message_colors_animated:flags.2?true base_theme:BaseTheme accent_color:int outbox_accent_color:flags.3?int message_colors:flags.0?Vector<int> wallpaper:flags.1?InputWallPaper wallpaper_settings:flags.1?WallPaperSettings = InputThemeSettings;
```

## Result type

`InputThemeSettings`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| message_colors_animated | flags.2?true | flags.2 | — |  |
| base_theme | BaseTheme | — | — |  |
| accent_color | int | — | — |  |
| outbox_accent_color | flags.3?int | flags.3 | — |  |
| message_colors | flags.0?Vector<int> | flags.0 | — |  |
| wallpaper | flags.1?InputWallPaper | flags.1 | — |  |
| wallpaper_settings | flags.1?WallPaperSettings | flags.1 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| message_colors_animated | 2 | Controlled by `flags`; present when this bit is set. |
| outbox_accent_color | 3 | Controlled by `flags`; present when this bit is set. |
| message_colors | 0 | Controlled by `flags`; present when this bit is set. |
| wallpaper | 1 | Controlled by `flags`; present when this bit is set. |
| wallpaper_settings | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import InputThemeSettings
```

Public access: `miniproto.raw.types.InputThemeSettings`.

## Result family

[`InputThemeSettings`](/reference/telegram/types/results/input-theme-settings/)

## Relationships

- Result family: [`InputThemeSettings`](/reference/telegram/types/results/input-theme-settings/)
- Accepted by: [`account.createTheme()`](/reference/telegram/functions/account/create-theme/), [`account.updateTheme()`](/reference/telegram/functions/account/update-theme/)

[Schema sources](/reference/telegram/#provenance)
