# messages.favedStickers

Source: https://edm115.github.io/miniproto/reference/telegram/types/messages/faved-stickers/

## Signature

```tl
messages.favedStickers#2cb51097 hash:long packs:Vector<StickerPack> stickers:Vector<Document> = messages.FavedStickers;
```

## Result type

`messages.FavedStickers`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| hash | long | — | — |  |
| packs | Vector<StickerPack> | — | — |  |
| stickers | Vector<Document> | — | — |  |

## Python binding

```python
from miniproto.raw.types import MessagesFavedStickers
```

Public access: `miniproto.raw.types.MessagesFavedStickers`.

## Result family

[`messages.FavedStickers`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-faved-stickers.md)

## Relationships

- Result family: [`messages.FavedStickers`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-faved-stickers.md)
- Related constructors: [`messages.favedStickersNotModified`](https://edm115.github.io/miniproto/reference/telegram/types/messages/faved-stickers-not-modified.md)
- Returned by: [`messages.getFavedStickers()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-faved-stickers.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
