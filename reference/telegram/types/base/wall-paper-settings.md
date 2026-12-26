# wallPaperSettings

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/wall-paper-settings/

## Signature

```tl
wallPaperSettings#372efcd0 flags:# blur:flags.1?true motion:flags.2?true background_color:flags.0?int second_background_color:flags.4?int third_background_color:flags.5?int fourth_background_color:flags.6?int intensity:flags.3?int rotation:flags.4?int emoticon:flags.7?string = WallPaperSettings;
```

## Result type

`WallPaperSettings`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| blur | flags.1?true | flags.1 | — |  |
| motion | flags.2?true | flags.2 | — |  |
| background_color | flags.0?int | flags.0 | — |  |
| second_background_color | flags.4?int | flags.4 | — |  |
| third_background_color | flags.5?int | flags.5 | — |  |
| fourth_background_color | flags.6?int | flags.6 | — |  |
| intensity | flags.3?int | flags.3 | — |  |
| rotation | flags.4?int | flags.4 | — |  |
| emoticon | flags.7?string | flags.7 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| blur | 1 | Controlled by `flags`; present when this bit is set. |
| motion | 2 | Controlled by `flags`; present when this bit is set. |
| background_color | 0 | Controlled by `flags`; present when this bit is set. |
| second_background_color | 4 | Controlled by `flags`; present when this bit is set. |
| third_background_color | 5 | Controlled by `flags`; present when this bit is set. |
| fourth_background_color | 6 | Controlled by `flags`; present when this bit is set. |
| intensity | 3 | Controlled by `flags`; present when this bit is set. |
| rotation | 4 | Controlled by `flags`; present when this bit is set. |
| emoticon | 7 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import WallPaperSettings
```

Public access: `miniproto.raw.types.WallPaperSettings`.

## Result family

[`WallPaperSettings`](https://edm115.github.io/miniproto/reference/telegram/types/results/wall-paper-settings.md)

## Relationships

- Result family: [`WallPaperSettings`](https://edm115.github.io/miniproto/reference/telegram/types/results/wall-paper-settings.md)
- Accepted by: [`account.installWallPaper()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/install-wall-paper.md), [`account.saveWallPaper()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/save-wall-paper.md), [`account.uploadWallPaper()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/upload-wall-paper.md), [`messages.setChatWallPaper()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/set-chat-wall-paper.md), [`inputThemeSettings`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-theme-settings.md), [`wallPaper`](https://edm115.github.io/miniproto/reference/telegram/types/base/wall-paper.md), [`wallPaperNoFile`](https://edm115.github.io/miniproto/reference/telegram/types/base/wall-paper-no-file.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
