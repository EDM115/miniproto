---
title: "webPageAttributeStory"
description: "Telegram type webPageAttributeStory returning WebPageAttribute."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "webPageAttributeStory"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x2e94c3e7"
---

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

[`WebPageAttribute`](/reference/telegram/types/results/web-page-attribute/)

## Relationships

- Result family: [`WebPageAttribute`](/reference/telegram/types/results/web-page-attribute/)
- Related constructors: [`webPageAttributeAiComposeTone`](/reference/telegram/types/base/web-page-attribute-ai-compose-tone/), [`webPageAttributeStarGiftAuction`](/reference/telegram/types/base/web-page-attribute-star-gift-auction/), [`webPageAttributeStarGiftCollection`](/reference/telegram/types/base/web-page-attribute-star-gift-collection/), [`webPageAttributeStickerSet`](/reference/telegram/types/base/web-page-attribute-sticker-set/), [`webPageAttributeTheme`](/reference/telegram/types/base/web-page-attribute-theme/), [`webPageAttributeUniqueStarGift`](/reference/telegram/types/base/web-page-attribute-unique-star-gift/)
- Accepted by: [`webPage`](/reference/telegram/types/base/web-page/)

[Schema sources](/reference/telegram/#provenance)
