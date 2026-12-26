# messages.foundStickers

Source: https://edm115.github.io/miniproto/reference/telegram/types/messages/found-stickers/

## Signature

```tl
messages.foundStickers#82c9e290 flags:# next_offset:flags.0?int hash:long stickers:Vector<Document> = messages.FoundStickers;
```

## Result type

`messages.FoundStickers`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| next_offset | flags.0?int | flags.0 | — |  |
| hash | long | — | — |  |
| stickers | Vector<Document> | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| next_offset | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import MessagesFoundStickers
```

Public access: `miniproto.raw.types.MessagesFoundStickers`.

## Result family

[`messages.FoundStickers`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-found-stickers.md)

## Relationships

- Result family: [`messages.FoundStickers`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-found-stickers.md)
- Related constructors: [`messages.foundStickersNotModified`](https://edm115.github.io/miniproto/reference/telegram/types/messages/found-stickers-not-modified.md)
- Returned by: [`messages.searchStickers()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/search-stickers.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
