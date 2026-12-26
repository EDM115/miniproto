# messages.archivedStickers

Source: https://edm115.github.io/miniproto/reference/telegram/types/messages/archived-stickers/

## Signature

```tl
messages.archivedStickers#4fcba9c8 count:int sets:Vector<StickerSetCovered> = messages.ArchivedStickers;
```

## Result type

`messages.ArchivedStickers`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| count | int | — | — |  |
| sets | Vector<StickerSetCovered> | — | — |  |

## Python binding

```python
from miniproto.raw.types import MessagesArchivedStickers
```

Public access: `miniproto.raw.types.MessagesArchivedStickers`.

## Result family

[`messages.ArchivedStickers`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-archived-stickers.md)

## Relationships

- Result family: [`messages.ArchivedStickers`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-archived-stickers.md)
- Returned by: [`messages.getArchivedStickers()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-archived-stickers.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
