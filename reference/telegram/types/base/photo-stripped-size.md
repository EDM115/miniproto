# photoStrippedSize

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/photo-stripped-size/

## Signature

```tl
photoStrippedSize#e0b0bc2e type:string bytes:bytes = PhotoSize;
```

## Result type

`PhotoSize`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| type | string | — | — |  |
| bytes | bytes | — | — |  |

## Python binding

```python
from miniproto.raw.types import PhotoStrippedSize
```

Public access: `miniproto.raw.types.PhotoStrippedSize`.

## Result family

[`PhotoSize`](https://edm115.github.io/miniproto/reference/telegram/types/results/photo-size.md)

## Relationships

- Result family: [`PhotoSize`](https://edm115.github.io/miniproto/reference/telegram/types/results/photo-size.md)
- Related constructors: [`photoCachedSize`](https://edm115.github.io/miniproto/reference/telegram/types/base/photo-cached-size.md), [`photoPathSize`](https://edm115.github.io/miniproto/reference/telegram/types/base/photo-path-size.md), [`photoSize`](https://edm115.github.io/miniproto/reference/telegram/types/base/photo-size.md), [`photoSizeEmpty`](https://edm115.github.io/miniproto/reference/telegram/types/base/photo-size-empty.md), [`photoSizeProgressive`](https://edm115.github.io/miniproto/reference/telegram/types/base/photo-size-progressive.md)
- Accepted by: [`document`](https://edm115.github.io/miniproto/reference/telegram/types/base/document.md), [`messageExtendedMediaPreview`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-extended-media-preview.md), [`photo`](https://edm115.github.io/miniproto/reference/telegram/types/base/photo.md), [`stickerSet`](https://edm115.github.io/miniproto/reference/telegram/types/base/sticker-set.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
