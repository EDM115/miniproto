# photoSizeProgressive

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/photo-size-progressive/

## Signature

```tl
photoSizeProgressive#fa3efb95 type:string w:int h:int sizes:Vector<int> = PhotoSize;
```

## Result type

`PhotoSize`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| type | string | — | — |  |
| w | int | — | — |  |
| h | int | — | — |  |
| sizes | Vector<int> | — | — |  |

## Python binding

```python
from miniproto.raw.types import PhotoSizeProgressive
```

Public access: `miniproto.raw.types.PhotoSizeProgressive`.

## Result family

[`PhotoSize`](https://edm115.github.io/miniproto/reference/telegram/types/results/photo-size.md)

## Relationships

- Result family: [`PhotoSize`](https://edm115.github.io/miniproto/reference/telegram/types/results/photo-size.md)
- Related constructors: [`photoCachedSize`](https://edm115.github.io/miniproto/reference/telegram/types/base/photo-cached-size.md), [`photoPathSize`](https://edm115.github.io/miniproto/reference/telegram/types/base/photo-path-size.md), [`photoSize`](https://edm115.github.io/miniproto/reference/telegram/types/base/photo-size.md), [`photoSizeEmpty`](https://edm115.github.io/miniproto/reference/telegram/types/base/photo-size-empty.md), [`photoStrippedSize`](https://edm115.github.io/miniproto/reference/telegram/types/base/photo-stripped-size.md)
- Accepted by: [`document`](https://edm115.github.io/miniproto/reference/telegram/types/base/document.md), [`messageExtendedMediaPreview`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-extended-media-preview.md), [`photo`](https://edm115.github.io/miniproto/reference/telegram/types/base/photo.md), [`stickerSet`](https://edm115.github.io/miniproto/reference/telegram/types/base/sticker-set.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
