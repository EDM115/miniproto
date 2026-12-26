# webPageAttributeStickerSet

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/web-page-attribute-sticker-set/

## Signature

```tl
webPageAttributeStickerSet#50cc03d3 flags:# emojis:flags.0?true text_color:flags.1?true stickers:Vector<Document> = WebPageAttribute;
```

## Result type

`WebPageAttribute`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| emojis | flags.0?true | flags.0 | — |  |
| text_color | flags.1?true | flags.1 | — |  |
| stickers | Vector<Document> | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| emojis | 0 | Controlled by `flags`; present when this bit is set. |
| text_color | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import WebPageAttributeStickerSet
```

Public access: `miniproto.raw.types.WebPageAttributeStickerSet`.

## Result family

[`WebPageAttribute`](https://edm115.github.io/miniproto/reference/telegram/types/results/web-page-attribute.md)

## Relationships

- Result family: [`WebPageAttribute`](https://edm115.github.io/miniproto/reference/telegram/types/results/web-page-attribute.md)
- Related constructors: [`webPageAttributeAiComposeTone`](https://edm115.github.io/miniproto/reference/telegram/types/base/web-page-attribute-ai-compose-tone.md), [`webPageAttributeStarGiftAuction`](https://edm115.github.io/miniproto/reference/telegram/types/base/web-page-attribute-star-gift-auction.md), [`webPageAttributeStarGiftCollection`](https://edm115.github.io/miniproto/reference/telegram/types/base/web-page-attribute-star-gift-collection.md), [`webPageAttributeStory`](https://edm115.github.io/miniproto/reference/telegram/types/base/web-page-attribute-story.md), [`webPageAttributeTheme`](https://edm115.github.io/miniproto/reference/telegram/types/base/web-page-attribute-theme.md), [`webPageAttributeUniqueStarGift`](https://edm115.github.io/miniproto/reference/telegram/types/base/web-page-attribute-unique-star-gift.md)
- Accepted by: [`webPage`](https://edm115.github.io/miniproto/reference/telegram/types/base/web-page.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
