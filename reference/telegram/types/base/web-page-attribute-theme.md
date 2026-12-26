# webPageAttributeTheme

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/web-page-attribute-theme/

## Signature

```tl
webPageAttributeTheme#54b56617 flags:# documents:flags.0?Vector<Document> settings:flags.1?ThemeSettings = WebPageAttribute;
```

## Result type

`WebPageAttribute`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| documents | flags.0?Vector<Document> | flags.0 | — |  |
| settings | flags.1?ThemeSettings | flags.1 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| documents | 0 | Controlled by `flags`; present when this bit is set. |
| settings | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import WebPageAttributeTheme
```

Public access: `miniproto.raw.types.WebPageAttributeTheme`.

## Result family

[`WebPageAttribute`](https://edm115.github.io/miniproto/reference/telegram/types/results/web-page-attribute.md)

## Relationships

- Result family: [`WebPageAttribute`](https://edm115.github.io/miniproto/reference/telegram/types/results/web-page-attribute.md)
- Related constructors: [`webPageAttributeAiComposeTone`](https://edm115.github.io/miniproto/reference/telegram/types/base/web-page-attribute-ai-compose-tone.md), [`webPageAttributeStarGiftAuction`](https://edm115.github.io/miniproto/reference/telegram/types/base/web-page-attribute-star-gift-auction.md), [`webPageAttributeStarGiftCollection`](https://edm115.github.io/miniproto/reference/telegram/types/base/web-page-attribute-star-gift-collection.md), [`webPageAttributeStickerSet`](https://edm115.github.io/miniproto/reference/telegram/types/base/web-page-attribute-sticker-set.md), [`webPageAttributeStory`](https://edm115.github.io/miniproto/reference/telegram/types/base/web-page-attribute-story.md), [`webPageAttributeUniqueStarGift`](https://edm115.github.io/miniproto/reference/telegram/types/base/web-page-attribute-unique-star-gift.md)
- Accepted by: [`webPage`](https://edm115.github.io/miniproto/reference/telegram/types/base/web-page.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
