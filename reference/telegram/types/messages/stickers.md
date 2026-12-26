# messages.stickers

Source: https://edm115.github.io/miniproto/reference/telegram/types/messages/stickers/

## Signature

```tl
messages.stickers#30a6ec7e hash:long stickers:Vector<Document> = messages.Stickers;
```

## Result type

`messages.Stickers`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| hash | long | — | — |  |
| stickers | Vector<Document> | — | — |  |

## Python binding

```python
from miniproto.raw.types import MessagesStickers
```

Public access: `miniproto.raw.types.MessagesStickers`.

## Result family

[`messages.Stickers`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-stickers.md)

## Relationships

- Result family: [`messages.Stickers`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-stickers.md)
- Related constructors: [`messages.stickersNotModified`](https://edm115.github.io/miniproto/reference/telegram/types/messages/stickers-not-modified.md)
- Returned by: [`messages.getStickers()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-stickers.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
