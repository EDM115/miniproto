# messageExtendedMediaPreview

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/message-extended-media-preview/

## Signature

```tl
messageExtendedMediaPreview#ad628cc8 flags:# w:flags.0?int h:flags.0?int thumb:flags.1?PhotoSize video_duration:flags.2?int = MessageExtendedMedia;
```

## Result type

`MessageExtendedMedia`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| w | flags.0?int | flags.0 | — |  |
| h | flags.0?int | flags.0 | — |  |
| thumb | flags.1?PhotoSize | flags.1 | — |  |
| video_duration | flags.2?int | flags.2 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| w | 0 | Controlled by `flags`; present when this bit is set. |
| h | 0 | Controlled by `flags`; present when this bit is set. |
| thumb | 1 | Controlled by `flags`; present when this bit is set. |
| video_duration | 2 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import MessageExtendedMediaPreview
```

Public access: `miniproto.raw.types.MessageExtendedMediaPreview`.

## Result family

[`MessageExtendedMedia`](https://edm115.github.io/miniproto/reference/telegram/types/results/message-extended-media.md)

## Relationships

- Result family: [`MessageExtendedMedia`](https://edm115.github.io/miniproto/reference/telegram/types/results/message-extended-media.md)
- Related constructors: [`messageExtendedMedia`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-extended-media.md)
- Accepted by: [`messageMediaInvoice`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-media-invoice.md), [`messageMediaPaidMedia`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-media-paid-media.md), [`updateMessageExtendedMedia`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-message-extended-media.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
