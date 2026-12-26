# messages.myStickers

Source: https://edm115.github.io/miniproto/reference/telegram/types/messages/my-stickers/

## Signature

```tl
messages.myStickers#faff629d count:int sets:Vector<StickerSetCovered> = messages.MyStickers;
```

## Result type

`messages.MyStickers`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| count | int | — | — |  |
| sets | Vector<StickerSetCovered> | — | — |  |

## Python binding

```python
from miniproto.raw.types import MessagesMyStickers
```

Public access: `miniproto.raw.types.MessagesMyStickers`.

## Result family

[`messages.MyStickers`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-my-stickers.md)

## Relationships

- Result family: [`messages.MyStickers`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-my-stickers.md)
- Returned by: [`messages.getMyStickers()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-my-stickers.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
