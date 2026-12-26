# messages.recentStickers

Source: https://edm115.github.io/miniproto/reference/telegram/types/messages/recent-stickers/

## Signature

```tl
messages.recentStickers#88d37c56 hash:long packs:Vector<StickerPack> stickers:Vector<Document> dates:Vector<int> = messages.RecentStickers;
```

## Result type

`messages.RecentStickers`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| hash | long | — | — |  |
| packs | Vector<StickerPack> | — | — |  |
| stickers | Vector<Document> | — | — |  |
| dates | Vector<int> | — | — |  |

## Python binding

```python
from miniproto.raw.types import MessagesRecentStickers
```

Public access: `miniproto.raw.types.MessagesRecentStickers`.

## Result family

[`messages.RecentStickers`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-recent-stickers.md)

## Relationships

- Result family: [`messages.RecentStickers`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-recent-stickers.md)
- Related constructors: [`messages.recentStickersNotModified`](https://edm115.github.io/miniproto/reference/telegram/types/messages/recent-stickers-not-modified.md)
- Returned by: [`messages.getRecentStickers()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-recent-stickers.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
