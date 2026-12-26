# stickerPack

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/sticker-pack/

## Signature

```tl
stickerPack#12b299d4 emoticon:string documents:Vector<long> = StickerPack;
```

## Result type

`StickerPack`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| emoticon | string | — | — |  |
| documents | Vector<long> | — | — |  |

## Python binding

```python
from miniproto.raw.types import StickerPack
```

Public access: `miniproto.raw.types.StickerPack`.

## Result family

[`StickerPack`](https://edm115.github.io/miniproto/reference/telegram/types/results/sticker-pack.md)

## Relationships

- Result family: [`StickerPack`](https://edm115.github.io/miniproto/reference/telegram/types/results/sticker-pack.md)
- Accepted by: [`messages.favedStickers`](https://edm115.github.io/miniproto/reference/telegram/types/messages/faved-stickers.md), [`messages.recentStickers`](https://edm115.github.io/miniproto/reference/telegram/types/messages/recent-stickers.md), [`messages.stickerSet`](https://edm115.github.io/miniproto/reference/telegram/types/messages/sticker-set.md), [`stickerSetFullCovered`](https://edm115.github.io/miniproto/reference/telegram/types/base/sticker-set-full-covered.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
