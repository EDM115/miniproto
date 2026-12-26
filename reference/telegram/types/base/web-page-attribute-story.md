# webPageAttributeStory

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/web-page-attribute-story/

## Signature

```tl
webPageAttributeStory#2e94c3e7 flags:# peer:Peer id:int story:flags.0?StoryItem = WebPageAttribute;
```

## Result type

`WebPageAttribute`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| peer | Peer | — | — |  |
| id | int | — | — |  |
| story | flags.0?StoryItem | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| story | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import WebPageAttributeStory
```

Public access: `miniproto.raw.types.WebPageAttributeStory`.

## Result family

[`WebPageAttribute`](https://edm115.github.io/miniproto/reference/telegram/types/results/web-page-attribute.md)

## Relationships

- Result family: [`WebPageAttribute`](https://edm115.github.io/miniproto/reference/telegram/types/results/web-page-attribute.md)
- Related constructors: [`webPageAttributeAiComposeTone`](https://edm115.github.io/miniproto/reference/telegram/types/base/web-page-attribute-ai-compose-tone.md), [`webPageAttributeStarGiftAuction`](https://edm115.github.io/miniproto/reference/telegram/types/base/web-page-attribute-star-gift-auction.md), [`webPageAttributeStarGiftCollection`](https://edm115.github.io/miniproto/reference/telegram/types/base/web-page-attribute-star-gift-collection.md), [`webPageAttributeStickerSet`](https://edm115.github.io/miniproto/reference/telegram/types/base/web-page-attribute-sticker-set.md), [`webPageAttributeTheme`](https://edm115.github.io/miniproto/reference/telegram/types/base/web-page-attribute-theme.md), [`webPageAttributeUniqueStarGift`](https://edm115.github.io/miniproto/reference/telegram/types/base/web-page-attribute-unique-star-gift.md)
- Accepted by: [`webPage`](https://edm115.github.io/miniproto/reference/telegram/types/base/web-page.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
