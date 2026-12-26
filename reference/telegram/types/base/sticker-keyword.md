# stickerKeyword

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/sticker-keyword/

## Signature

```tl
stickerKeyword#fcfeb29c document_id:long keyword:Vector<string> = StickerKeyword;
```

## Result type

`StickerKeyword`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| document_id | long | — | — |  |
| keyword | Vector<string> | — | — |  |

## Python binding

```python
from miniproto.raw.types import StickerKeyword
```

Public access: `miniproto.raw.types.StickerKeyword`.

## Result family

[`StickerKeyword`](https://edm115.github.io/miniproto/reference/telegram/types/results/sticker-keyword.md)

## Relationships

- Result family: [`StickerKeyword`](https://edm115.github.io/miniproto/reference/telegram/types/results/sticker-keyword.md)
- Accepted by: [`messages.stickerSet`](https://edm115.github.io/miniproto/reference/telegram/types/messages/sticker-set.md), [`stickerSetFullCovered`](https://edm115.github.io/miniproto/reference/telegram/types/base/sticker-set-full-covered.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
