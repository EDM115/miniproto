---
title: "pageBlockBlockquoteBlocks"
description: "Telegram type pageBlockBlockquoteBlocks returning PageBlock."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "pageBlockBlockquoteBlocks"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x2613f896"
---

## Signature

```tl
pageBlockBlockquoteBlocks#2613f896 flags:# collapsed:flags.0?true blocks:Vector<PageBlock> caption:RichText = PageBlock;
```

## Result type

`PageBlock`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| collapsed | flags.0?true | flags.0 | — |  |
| blocks | Vector<PageBlock> | — | — |  |
| caption | RichText | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| collapsed | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import PageBlockBlockquoteBlocks
```

Public access: `miniproto.raw.types.PageBlockBlockquoteBlocks`.

## Result family

[`PageBlock`](/reference/telegram/types/results/page-block/)

## Relationships

- Result family: [`PageBlock`](/reference/telegram/types/results/page-block/)
- Related constructors: [`inputPageBlockMap`](/reference/telegram/types/base/input-page-block-map/), [`pageBlockAnchor`](/reference/telegram/types/base/page-block-anchor/), [`pageBlockAudio`](/reference/telegram/types/base/page-block-audio/), [`pageBlockAuthorDate`](/reference/telegram/types/base/page-block-author-date/), [`pageBlockBlockquote`](/reference/telegram/types/base/page-block-blockquote/), [`pageBlockButtonRow`](/reference/telegram/types/base/page-block-button-row/), [`pageBlockChannel`](/reference/telegram/types/base/page-block-channel/), [`pageBlockCollage`](/reference/telegram/types/base/page-block-collage/), [`pageBlockCover`](/reference/telegram/types/base/page-block-cover/), [`pageBlockDetails`](/reference/telegram/types/base/page-block-details/), [`pageBlockDivider`](/reference/telegram/types/base/page-block-divider/), [`pageBlockDocument`](/reference/telegram/types/base/page-block-document/), [`pageBlockEmbed`](/reference/telegram/types/base/page-block-embed/), [`pageBlockEmbedPost`](/reference/telegram/types/base/page-block-embed-post/), [`pageBlockFooter`](/reference/telegram/types/base/page-block-footer/), [`pageBlockHeader`](/reference/telegram/types/base/page-block-header/), [`pageBlockHeading1`](/reference/telegram/types/base/page-block-heading1/), [`pageBlockHeading2`](/reference/telegram/types/base/page-block-heading2/), [`pageBlockHeading3`](/reference/telegram/types/base/page-block-heading3/), [`pageBlockHeading4`](/reference/telegram/types/base/page-block-heading4/), [`pageBlockHeading5`](/reference/telegram/types/base/page-block-heading5/), [`pageBlockHeading6`](/reference/telegram/types/base/page-block-heading6/), [`pageBlockKicker`](/reference/telegram/types/base/page-block-kicker/), [`pageBlockList`](/reference/telegram/types/base/page-block-list/), [`pageBlockMap`](/reference/telegram/types/base/page-block-map/), [`pageBlockMath`](/reference/telegram/types/base/page-block-math/), [`pageBlockOrderedList`](/reference/telegram/types/base/page-block-ordered-list/), [`pageBlockParagraph`](/reference/telegram/types/base/page-block-paragraph/), [`pageBlockPhoto`](/reference/telegram/types/base/page-block-photo/), [`pageBlockPreformatted`](/reference/telegram/types/base/page-block-preformatted/), [`pageBlockPullquote`](/reference/telegram/types/base/page-block-pullquote/), [`pageBlockRelatedArticles`](/reference/telegram/types/base/page-block-related-articles/), [`pageBlockSlideshow`](/reference/telegram/types/base/page-block-slideshow/), [`pageBlockSubheader`](/reference/telegram/types/base/page-block-subheader/), [`pageBlockSubtitle`](/reference/telegram/types/base/page-block-subtitle/), [`pageBlockTable`](/reference/telegram/types/base/page-block-table/), [`pageBlockThinking`](/reference/telegram/types/base/page-block-thinking/), [`pageBlockTitle`](/reference/telegram/types/base/page-block-title/), [`pageBlockUnsupported`](/reference/telegram/types/base/page-block-unsupported/), [`pageBlockVideo`](/reference/telegram/types/base/page-block-video/)
- Accepted by: [`inputRichMessage`](/reference/telegram/types/base/input-rich-message/), [`page`](/reference/telegram/types/base/page/), [`pageBlockBlockquoteBlocks`](/reference/telegram/types/base/page-block-blockquote-blocks/), [`pageBlockCollage`](/reference/telegram/types/base/page-block-collage/), [`pageBlockCover`](/reference/telegram/types/base/page-block-cover/), [`pageBlockDetails`](/reference/telegram/types/base/page-block-details/), [`pageBlockEmbedPost`](/reference/telegram/types/base/page-block-embed-post/), [`pageBlockSlideshow`](/reference/telegram/types/base/page-block-slideshow/), [`pageListItemBlocks`](/reference/telegram/types/base/page-list-item-blocks/), [`pageListOrderedItemBlocks`](/reference/telegram/types/base/page-list-ordered-item-blocks/), [`richMessage`](/reference/telegram/types/base/rich-message/)

[Schema sources](/reference/telegram/#provenance)
