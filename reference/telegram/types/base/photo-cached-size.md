# photoCachedSize

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/photo-cached-size/

## Signature

```tl
photoCachedSize#021e1ad6 type:string w:int h:int bytes:bytes = PhotoSize;
```

## Result type

`PhotoSize`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| type | string | — | — |  |
| w | int | — | — |  |
| h | int | — | — |  |
| bytes | bytes | — | — |  |

## Python binding

```python
from miniproto.raw.types import PhotoCachedSize
```

Public access: `miniproto.raw.types.PhotoCachedSize`.

## Result family

[`PhotoSize`](https://edm115.github.io/miniproto/reference/telegram/types/results/photo-size.md)

## Relationships

- Result family: [`PhotoSize`](https://edm115.github.io/miniproto/reference/telegram/types/results/photo-size.md)
- Related constructors: [`photoPathSize`](https://edm115.github.io/miniproto/reference/telegram/types/base/photo-path-size.md), [`photoSize`](https://edm115.github.io/miniproto/reference/telegram/types/base/photo-size.md), [`photoSizeEmpty`](https://edm115.github.io/miniproto/reference/telegram/types/base/photo-size-empty.md), [`photoSizeProgressive`](https://edm115.github.io/miniproto/reference/telegram/types/base/photo-size-progressive.md), [`photoStrippedSize`](https://edm115.github.io/miniproto/reference/telegram/types/base/photo-stripped-size.md)
- Accepted by: [`document`](https://edm115.github.io/miniproto/reference/telegram/types/base/document.md), [`messageExtendedMediaPreview`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-extended-media-preview.md), [`photo`](https://edm115.github.io/miniproto/reference/telegram/types/base/photo.md), [`stickerSet`](https://edm115.github.io/miniproto/reference/telegram/types/base/sticker-set.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
