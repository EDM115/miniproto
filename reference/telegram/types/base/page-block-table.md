# pageBlockTable

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/page-block-table/

## Signature

```tl
pageBlockTable#bf4dea82 flags:# bordered:flags.0?true striped:flags.1?true compact:flags.2?true title:RichText rows:Vector<PageTableRow> = PageBlock;
```

## Result type

`PageBlock`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| bordered | flags.0?true | flags.0 | — |  |
| striped | flags.1?true | flags.1 | — |  |
| compact | flags.2?true | flags.2 | — |  |
| title | RichText | — | — |  |
| rows | Vector<PageTableRow> | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| bordered | 0 | Controlled by `flags`; present when this bit is set. |
| striped | 1 | Controlled by `flags`; present when this bit is set. |
| compact | 2 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import PageBlockTable
```

Public access: `miniproto.raw.types.PageBlockTable`.

## Result family

[`PageBlock`](https://edm115.github.io/miniproto/reference/telegram/types/results/page-block.md)

## Relationships

- Result family: [`PageBlock`](https://edm115.github.io/miniproto/reference/telegram/types/results/page-block.md)
- Related constructors: [`inputPageBlockMap`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-page-block-map.md), [`pageBlockAnchor`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-block-anchor.md), [`pageBlockAudio`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-block-audio.md), [`pageBlockAuthorDate`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-block-author-date.md), [`pageBlockBlockquote`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-block-blockquote.md), [`pageBlockBlockquoteBlocks`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-block-blockquote-blocks.md), [`pageBlockButtonRow`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-block-button-row.md), [`pageBlockChannel`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-block-channel.md), [`pageBlockCollage`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-block-collage.md), [`pageBlockCover`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-block-cover.md), [`pageBlockDetails`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-block-details.md), [`pageBlockDivider`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-block-divider.md), [`pageBlockDocument`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-block-document.md), [`pageBlockEmbed`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-block-embed.md), [`pageBlockEmbedPost`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-block-embed-post.md), [`pageBlockFooter`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-block-footer.md), [`pageBlockHeader`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-block-header.md), [`pageBlockHeading1`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-block-heading1.md), [`pageBlockHeading2`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-block-heading2.md), [`pageBlockHeading3`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-block-heading3.md), [`pageBlockHeading4`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-block-heading4.md), [`pageBlockHeading5`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-block-heading5.md), [`pageBlockHeading6`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-block-heading6.md), [`pageBlockKicker`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-block-kicker.md), [`pageBlockList`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-block-list.md), [`pageBlockMap`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-block-map.md), [`pageBlockMath`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-block-math.md), [`pageBlockOrderedList`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-block-ordered-list.md), [`pageBlockParagraph`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-block-paragraph.md), [`pageBlockPhoto`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-block-photo.md), [`pageBlockPreformatted`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-block-preformatted.md), [`pageBlockPullquote`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-block-pullquote.md), [`pageBlockRelatedArticles`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-block-related-articles.md), [`pageBlockSlideshow`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-block-slideshow.md), [`pageBlockSubheader`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-block-subheader.md), [`pageBlockSubtitle`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-block-subtitle.md), [`pageBlockThinking`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-block-thinking.md), [`pageBlockTitle`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-block-title.md), [`pageBlockUnsupported`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-block-unsupported.md), [`pageBlockVideo`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-block-video.md)
- Accepted by: [`inputRichMessage`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-rich-message.md), [`page`](https://edm115.github.io/miniproto/reference/telegram/types/base/page.md), [`pageBlockBlockquoteBlocks`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-block-blockquote-blocks.md), [`pageBlockCollage`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-block-collage.md), [`pageBlockCover`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-block-cover.md), [`pageBlockDetails`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-block-details.md), [`pageBlockEmbedPost`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-block-embed-post.md), [`pageBlockSlideshow`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-block-slideshow.md), [`pageListItemBlocks`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-list-item-blocks.md), [`pageListOrderedItemBlocks`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-list-ordered-item-blocks.md), [`richMessage`](https://edm115.github.io/miniproto/reference/telegram/types/base/rich-message.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
