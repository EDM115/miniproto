# pageBlockOrderedList

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/page-block-ordered-list/

## Signature

```tl
pageBlockOrderedList#1fd6f6c1 flags:# reversed:flags.2?true items:Vector<PageListOrderedItem> start:flags.0?int type:flags.1?string = PageBlock;
```

## Result type

`PageBlock`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| reversed | flags.2?true | flags.2 | — |  |
| items | Vector<PageListOrderedItem> | — | — |  |
| start | flags.0?int | flags.0 | — |  |
| type | flags.1?string | flags.1 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| reversed | 2 | Controlled by `flags`; present when this bit is set. |
| start | 0 | Controlled by `flags`; present when this bit is set. |
| type | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import PageBlockOrderedList
```

Public access: `miniproto.raw.types.PageBlockOrderedList`.

## Result family

[`PageBlock`](https://edm115.github.io/miniproto/reference/telegram/types/results/page-block.md)

## Relationships

- Result family: [`PageBlock`](https://edm115.github.io/miniproto/reference/telegram/types/results/page-block.md)
- Related constructors: [`inputPageBlockMap`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-page-block-map.md), [`pageBlockAnchor`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-block-anchor.md), [`pageBlockAudio`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-block-audio.md), [`pageBlockAuthorDate`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-block-author-date.md), [`pageBlockBlockquote`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-block-blockquote.md), [`pageBlockBlockquoteBlocks`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-block-blockquote-blocks.md), [`pageBlockButtonRow`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-block-button-row.md), [`pageBlockChannel`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-block-channel.md), [`pageBlockCollage`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-block-collage.md), [`pageBlockCover`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-block-cover.md), [`pageBlockDetails`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-block-details.md), [`pageBlockDivider`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-block-divider.md), [`pageBlockDocument`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-block-document.md), [`pageBlockEmbed`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-block-embed.md), [`pageBlockEmbedPost`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-block-embed-post.md), [`pageBlockFooter`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-block-footer.md), [`pageBlockHeader`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-block-header.md), [`pageBlockHeading1`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-block-heading1.md), [`pageBlockHeading2`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-block-heading2.md), [`pageBlockHeading3`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-block-heading3.md), [`pageBlockHeading4`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-block-heading4.md), [`pageBlockHeading5`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-block-heading5.md), [`pageBlockHeading6`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-block-heading6.md), [`pageBlockKicker`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-block-kicker.md), [`pageBlockList`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-block-list.md), [`pageBlockMap`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-block-map.md), [`pageBlockMath`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-block-math.md), [`pageBlockParagraph`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-block-paragraph.md), [`pageBlockPhoto`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-block-photo.md), [`pageBlockPreformatted`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-block-preformatted.md), [`pageBlockPullquote`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-block-pullquote.md), [`pageBlockRelatedArticles`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-block-related-articles.md), [`pageBlockSlideshow`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-block-slideshow.md), [`pageBlockSubheader`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-block-subheader.md), [`pageBlockSubtitle`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-block-subtitle.md), [`pageBlockTable`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-block-table.md), [`pageBlockThinking`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-block-thinking.md), [`pageBlockTitle`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-block-title.md), [`pageBlockUnsupported`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-block-unsupported.md), [`pageBlockVideo`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-block-video.md)
- Accepted by: [`inputRichMessage`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-rich-message.md), [`page`](https://edm115.github.io/miniproto/reference/telegram/types/base/page.md), [`pageBlockBlockquoteBlocks`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-block-blockquote-blocks.md), [`pageBlockCollage`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-block-collage.md), [`pageBlockCover`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-block-cover.md), [`pageBlockDetails`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-block-details.md), [`pageBlockEmbedPost`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-block-embed-post.md), [`pageBlockSlideshow`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-block-slideshow.md), [`pageListItemBlocks`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-list-item-blocks.md), [`pageListOrderedItemBlocks`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-list-ordered-item-blocks.md), [`richMessage`](https://edm115.github.io/miniproto/reference/telegram/types/base/rich-message.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
