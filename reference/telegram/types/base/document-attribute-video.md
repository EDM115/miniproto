# documentAttributeVideo

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/document-attribute-video/

## Signature

```tl
documentAttributeVideo#43c57c48 flags:# round_message:flags.0?true supports_streaming:flags.1?true nosound:flags.3?true duration:double w:int h:int preload_prefix_size:flags.2?int video_start_ts:flags.4?double video_codec:flags.5?string = DocumentAttribute;
```

## Result type

`DocumentAttribute`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| round_message | flags.0?true | flags.0 | — |  |
| supports_streaming | flags.1?true | flags.1 | — |  |
| nosound | flags.3?true | flags.3 | — |  |
| duration | double | — | — |  |
| w | int | — | — |  |
| h | int | — | — |  |
| preload_prefix_size | flags.2?int | flags.2 | — |  |
| video_start_ts | flags.4?double | flags.4 | — |  |
| video_codec | flags.5?string | flags.5 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| round_message | 0 | Controlled by `flags`; present when this bit is set. |
| supports_streaming | 1 | Controlled by `flags`; present when this bit is set. |
| nosound | 3 | Controlled by `flags`; present when this bit is set. |
| preload_prefix_size | 2 | Controlled by `flags`; present when this bit is set. |
| video_start_ts | 4 | Controlled by `flags`; present when this bit is set. |
| video_codec | 5 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import DocumentAttributeVideo
```

Public access: `miniproto.raw.types.DocumentAttributeVideo`.

## Result family

[`DocumentAttribute`](https://edm115.github.io/miniproto/reference/telegram/types/results/document-attribute.md)

## Relationships

- Result family: [`DocumentAttribute`](https://edm115.github.io/miniproto/reference/telegram/types/results/document-attribute.md)
- Related constructors: [`documentAttributeAnimated`](https://edm115.github.io/miniproto/reference/telegram/types/base/document-attribute-animated.md), [`documentAttributeAudio`](https://edm115.github.io/miniproto/reference/telegram/types/base/document-attribute-audio.md), [`documentAttributeCustomEmoji`](https://edm115.github.io/miniproto/reference/telegram/types/base/document-attribute-custom-emoji.md), [`documentAttributeFilename`](https://edm115.github.io/miniproto/reference/telegram/types/base/document-attribute-filename.md), [`documentAttributeHasStickers`](https://edm115.github.io/miniproto/reference/telegram/types/base/document-attribute-has-stickers.md), [`documentAttributeImageSize`](https://edm115.github.io/miniproto/reference/telegram/types/base/document-attribute-image-size.md), [`documentAttributeSticker`](https://edm115.github.io/miniproto/reference/telegram/types/base/document-attribute-sticker.md)
- Accepted by: [`document`](https://edm115.github.io/miniproto/reference/telegram/types/base/document.md), [`inputMediaUploadedDocument`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-media-uploaded-document.md), [`inputWebDocument`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-web-document.md), [`webDocument`](https://edm115.github.io/miniproto/reference/telegram/types/base/web-document.md), [`webDocumentNoProxy`](https://edm115.github.io/miniproto/reference/telegram/types/base/web-document-no-proxy.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
