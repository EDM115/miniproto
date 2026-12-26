# documentAttributeAudio

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/document-attribute-audio/

## Signature

```tl
documentAttributeAudio#9852f9c6 flags:# voice:flags.10?true duration:int title:flags.0?string performer:flags.1?string waveform:flags.2?bytes = DocumentAttribute;
```

## Result type

`DocumentAttribute`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| voice | flags.10?true | flags.10 | — |  |
| duration | int | — | — |  |
| title | flags.0?string | flags.0 | — |  |
| performer | flags.1?string | flags.1 | — |  |
| waveform | flags.2?bytes | flags.2 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| voice | 10 | Controlled by `flags`; present when this bit is set. |
| title | 0 | Controlled by `flags`; present when this bit is set. |
| performer | 1 | Controlled by `flags`; present when this bit is set. |
| waveform | 2 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import DocumentAttributeAudio
```

Public access: `miniproto.raw.types.DocumentAttributeAudio`.

## Result family

[`DocumentAttribute`](https://edm115.github.io/miniproto/reference/telegram/types/results/document-attribute.md)

## Relationships

- Result family: [`DocumentAttribute`](https://edm115.github.io/miniproto/reference/telegram/types/results/document-attribute.md)
- Related constructors: [`documentAttributeAnimated`](https://edm115.github.io/miniproto/reference/telegram/types/base/document-attribute-animated.md), [`documentAttributeCustomEmoji`](https://edm115.github.io/miniproto/reference/telegram/types/base/document-attribute-custom-emoji.md), [`documentAttributeFilename`](https://edm115.github.io/miniproto/reference/telegram/types/base/document-attribute-filename.md), [`documentAttributeHasStickers`](https://edm115.github.io/miniproto/reference/telegram/types/base/document-attribute-has-stickers.md), [`documentAttributeImageSize`](https://edm115.github.io/miniproto/reference/telegram/types/base/document-attribute-image-size.md), [`documentAttributeSticker`](https://edm115.github.io/miniproto/reference/telegram/types/base/document-attribute-sticker.md), [`documentAttributeVideo`](https://edm115.github.io/miniproto/reference/telegram/types/base/document-attribute-video.md)
- Accepted by: [`document`](https://edm115.github.io/miniproto/reference/telegram/types/base/document.md), [`inputMediaUploadedDocument`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-media-uploaded-document.md), [`inputWebDocument`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-web-document.md), [`webDocument`](https://edm115.github.io/miniproto/reference/telegram/types/base/web-document.md), [`webDocumentNoProxy`](https://edm115.github.io/miniproto/reference/telegram/types/base/web-document-no-proxy.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
