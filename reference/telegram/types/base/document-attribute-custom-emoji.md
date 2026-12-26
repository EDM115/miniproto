# documentAttributeCustomEmoji

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/document-attribute-custom-emoji/

## Signature

```tl
documentAttributeCustomEmoji#fd149899 flags:# free:flags.0?true text_color:flags.1?true alt:string stickerset:InputStickerSet = DocumentAttribute;
```

## Result type

`DocumentAttribute`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| free | flags.0?true | flags.0 | — |  |
| text_color | flags.1?true | flags.1 | — |  |
| alt | string | — | — |  |
| stickerset | InputStickerSet | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| free | 0 | Controlled by `flags`; present when this bit is set. |
| text_color | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import DocumentAttributeCustomEmoji
```

Public access: `miniproto.raw.types.DocumentAttributeCustomEmoji`.

## Result family

[`DocumentAttribute`](https://edm115.github.io/miniproto/reference/telegram/types/results/document-attribute.md)

## Relationships

- Result family: [`DocumentAttribute`](https://edm115.github.io/miniproto/reference/telegram/types/results/document-attribute.md)
- Related constructors: [`documentAttributeAnimated`](https://edm115.github.io/miniproto/reference/telegram/types/base/document-attribute-animated.md), [`documentAttributeAudio`](https://edm115.github.io/miniproto/reference/telegram/types/base/document-attribute-audio.md), [`documentAttributeFilename`](https://edm115.github.io/miniproto/reference/telegram/types/base/document-attribute-filename.md), [`documentAttributeHasStickers`](https://edm115.github.io/miniproto/reference/telegram/types/base/document-attribute-has-stickers.md), [`documentAttributeImageSize`](https://edm115.github.io/miniproto/reference/telegram/types/base/document-attribute-image-size.md), [`documentAttributeSticker`](https://edm115.github.io/miniproto/reference/telegram/types/base/document-attribute-sticker.md), [`documentAttributeVideo`](https://edm115.github.io/miniproto/reference/telegram/types/base/document-attribute-video.md)
- Accepted by: [`document`](https://edm115.github.io/miniproto/reference/telegram/types/base/document.md), [`inputMediaUploadedDocument`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-media-uploaded-document.md), [`inputWebDocument`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-web-document.md), [`webDocument`](https://edm115.github.io/miniproto/reference/telegram/types/base/web-document.md), [`webDocumentNoProxy`](https://edm115.github.io/miniproto/reference/telegram/types/base/web-document-no-proxy.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
