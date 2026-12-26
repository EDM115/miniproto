# documentAttributeSticker

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/document-attribute-sticker/

## Signature

```tl
documentAttributeSticker#6319d612 flags:# mask:flags.1?true alt:string stickerset:InputStickerSet mask_coords:flags.0?MaskCoords = DocumentAttribute;
```

## Result type

`DocumentAttribute`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| mask | flags.1?true | flags.1 | — |  |
| alt | string | — | — |  |
| stickerset | InputStickerSet | — | — |  |
| mask_coords | flags.0?MaskCoords | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| mask | 1 | Controlled by `flags`; present when this bit is set. |
| mask_coords | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import DocumentAttributeSticker
```

Public access: `miniproto.raw.types.DocumentAttributeSticker`.

## Result family

[`DocumentAttribute`](https://edm115.github.io/miniproto/reference/telegram/types/results/document-attribute.md)

## Relationships

- Result family: [`DocumentAttribute`](https://edm115.github.io/miniproto/reference/telegram/types/results/document-attribute.md)
- Related constructors: [`documentAttributeAnimated`](https://edm115.github.io/miniproto/reference/telegram/types/base/document-attribute-animated.md), [`documentAttributeAudio`](https://edm115.github.io/miniproto/reference/telegram/types/base/document-attribute-audio.md), [`documentAttributeCustomEmoji`](https://edm115.github.io/miniproto/reference/telegram/types/base/document-attribute-custom-emoji.md), [`documentAttributeFilename`](https://edm115.github.io/miniproto/reference/telegram/types/base/document-attribute-filename.md), [`documentAttributeHasStickers`](https://edm115.github.io/miniproto/reference/telegram/types/base/document-attribute-has-stickers.md), [`documentAttributeImageSize`](https://edm115.github.io/miniproto/reference/telegram/types/base/document-attribute-image-size.md), [`documentAttributeVideo`](https://edm115.github.io/miniproto/reference/telegram/types/base/document-attribute-video.md)
- Accepted by: [`document`](https://edm115.github.io/miniproto/reference/telegram/types/base/document.md), [`inputMediaUploadedDocument`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-media-uploaded-document.md), [`inputWebDocument`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-web-document.md), [`webDocument`](https://edm115.github.io/miniproto/reference/telegram/types/base/web-document.md), [`webDocumentNoProxy`](https://edm115.github.io/miniproto/reference/telegram/types/base/web-document-no-proxy.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
