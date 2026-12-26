# messages.foundStickersNotModified

Source: https://edm115.github.io/miniproto/reference/telegram/types/messages/found-stickers-not-modified/

## Signature

```tl
messages.foundStickersNotModified#6010c534 flags:# next_offset:flags.0?int = messages.FoundStickers;
```

## Result type

`messages.FoundStickers`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| next_offset | flags.0?int | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| next_offset | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import MessagesFoundStickersNotModified
```

Public access: `miniproto.raw.types.MessagesFoundStickersNotModified`.

## Result family

[`messages.FoundStickers`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-found-stickers.md)

## Relationships

- Result family: [`messages.FoundStickers`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-found-stickers.md)
- Related constructors: [`messages.foundStickers`](https://edm115.github.io/miniproto/reference/telegram/types/messages/found-stickers.md)
- Returned by: [`messages.searchStickers()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/search-stickers.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
