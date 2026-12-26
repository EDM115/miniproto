# themeSettings

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/theme-settings/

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

[`ThemeSettings`](https://edm115.github.io/miniproto/reference/telegram/types/results/theme-settings.md)

## Relationships

- Result family: [`ThemeSettings`](https://edm115.github.io/miniproto/reference/telegram/types/results/theme-settings.md)
- Accepted by: [`chatThemeUniqueGift`](https://edm115.github.io/miniproto/reference/telegram/types/base/chat-theme-unique-gift.md), [`theme`](https://edm115.github.io/miniproto/reference/telegram/types/base/theme.md), [`webPageAttributeTheme`](https://edm115.github.io/miniproto/reference/telegram/types/base/web-page-attribute-theme.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
