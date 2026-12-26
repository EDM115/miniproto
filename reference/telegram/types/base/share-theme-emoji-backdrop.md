# shareThemeEmojiBackdrop

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/share-theme-emoji-backdrop/

## Signature

```tl
shareThemeEmojiBackdrop#64b334e1 flags:# backdrop_id:flags.0?int emojis:flags.1?Vector<Reaction> = ShareTheme;
```

## Result type

`ShareTheme`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| backdrop_id | flags.0?int | flags.0 | — |  |
| emojis | flags.1?Vector<Reaction> | flags.1 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| backdrop_id | 0 | Controlled by `flags`; present when this bit is set. |
| emojis | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import ShareThemeEmojiBackdrop
```

Public access: `miniproto.raw.types.ShareThemeEmojiBackdrop`.

## Result family

[`ShareTheme`](https://edm115.github.io/miniproto/reference/telegram/types/results/share-theme.md)

## Relationships

- Result family: [`ShareTheme`](https://edm115.github.io/miniproto/reference/telegram/types/results/share-theme.md)
- Related constructors: [`inputShareThemeGift`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-share-theme-gift.md), [`shareThemeDefault`](https://edm115.github.io/miniproto/reference/telegram/types/base/share-theme-default.md), [`shareThemeGift`](https://edm115.github.io/miniproto/reference/telegram/types/base/share-theme-gift.md)
- Accepted by: [`messages.setShareTheme()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/set-share-theme.md), [`channelFull`](https://edm115.github.io/miniproto/reference/telegram/types/base/channel-full.md), [`userFull`](https://edm115.github.io/miniproto/reference/telegram/types/base/user-full.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
