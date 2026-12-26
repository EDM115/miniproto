# inputThemeSettings

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/input-theme-settings/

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

[`InputThemeSettings`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-theme-settings.md)

## Relationships

- Result family: [`InputThemeSettings`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-theme-settings.md)
- Accepted by: [`account.createTheme()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/create-theme.md), [`account.updateTheme()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/update-theme.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
