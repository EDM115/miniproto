# stickerSetNoCovered

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/sticker-set-no-covered/

## Signature

```tl
stickerSetNoCovered#77b15d1c set:StickerSet = StickerSetCovered;
```

## Result type

`StickerSetCovered`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| set | StickerSet | — | — |  |

## Python binding

```python
from miniproto.raw.types import StickerSetNoCovered
```

Public access: `miniproto.raw.types.StickerSetNoCovered`.

## Result family

[`StickerSetCovered`](https://edm115.github.io/miniproto/reference/telegram/types/results/sticker-set-covered.md)

## Relationships

- Result family: [`StickerSetCovered`](https://edm115.github.io/miniproto/reference/telegram/types/results/sticker-set-covered.md)
- Related constructors: [`stickerSetCovered`](https://edm115.github.io/miniproto/reference/telegram/types/base/sticker-set-covered.md), [`stickerSetFullCovered`](https://edm115.github.io/miniproto/reference/telegram/types/base/sticker-set-full-covered.md), [`stickerSetMultiCovered`](https://edm115.github.io/miniproto/reference/telegram/types/base/sticker-set-multi-covered.md)
- Accepted by: [`messages.archivedStickers`](https://edm115.github.io/miniproto/reference/telegram/types/messages/archived-stickers.md), [`messages.featuredStickers`](https://edm115.github.io/miniproto/reference/telegram/types/messages/featured-stickers.md), [`messages.foundStickerSets`](https://edm115.github.io/miniproto/reference/telegram/types/messages/found-sticker-sets.md), [`messages.myStickers`](https://edm115.github.io/miniproto/reference/telegram/types/messages/my-stickers.md), [`messages.stickerSetInstallResultArchive`](https://edm115.github.io/miniproto/reference/telegram/types/messages/sticker-set-install-result-archive.md), [`recentMeUrlStickerSet`](https://edm115.github.io/miniproto/reference/telegram/types/base/recent-me-url-sticker-set.md)
- Returned by: [`messages.getAttachedStickers()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-attached-stickers.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
