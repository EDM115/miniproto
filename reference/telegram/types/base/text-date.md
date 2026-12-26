# textDate

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/text-date/

## Signature

```tl
textDate#a5b45e2b flags:# relative:flags.0?true short_time:flags.1?true long_time:flags.2?true short_date:flags.3?true long_date:flags.4?true day_of_week:flags.5?true text:RichText date:int = RichText;
```

## Result type

`RichText`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| relative | flags.0?true | flags.0 | — |  |
| short_time | flags.1?true | flags.1 | — |  |
| long_time | flags.2?true | flags.2 | — |  |
| short_date | flags.3?true | flags.3 | — |  |
| long_date | flags.4?true | flags.4 | — |  |
| day_of_week | flags.5?true | flags.5 | — |  |
| text | RichText | — | — |  |
| date | int | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| relative | 0 | Controlled by `flags`; present when this bit is set. |
| short_time | 1 | Controlled by `flags`; present when this bit is set. |
| long_time | 2 | Controlled by `flags`; present when this bit is set. |
| short_date | 3 | Controlled by `flags`; present when this bit is set. |
| long_date | 4 | Controlled by `flags`; present when this bit is set. |
| day_of_week | 5 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import TextDate
```

Public access: `miniproto.raw.types.TextDate`.

## Result family

[`RichText`](https://edm115.github.io/miniproto/reference/telegram/types/results/rich-text.md)

## Relationships

- Result family: [`RichText`](https://edm115.github.io/miniproto/reference/telegram/types/results/rich-text.md)
- Related constructors: [`textAnchor`](https://edm115.github.io/miniproto/reference/telegram/types/base/text-anchor.md), [`textAutoEmail`](https://edm115.github.io/miniproto/reference/telegram/types/base/text-auto-email.md), [`textAutoPhone`](https://edm115.github.io/miniproto/reference/telegram/types/base/text-auto-phone.md), [`textAutoUrl`](https://edm115.github.io/miniproto/reference/telegram/types/base/text-auto-url.md), [`textBankCard`](https://edm115.github.io/miniproto/reference/telegram/types/base/text-bank-card.md), [`textBold`](https://edm115.github.io/miniproto/reference/telegram/types/base/text-bold.md), [`textBotCommand`](https://edm115.github.io/miniproto/reference/telegram/types/base/text-bot-command.md), [`textButton`](https://edm115.github.io/miniproto/reference/telegram/types/base/text-button.md), [`textCashtag`](https://edm115.github.io/miniproto/reference/telegram/types/base/text-cashtag.md), [`textConcat`](https://edm115.github.io/miniproto/reference/telegram/types/base/text-concat.md), [`textCustomEmoji`](https://edm115.github.io/miniproto/reference/telegram/types/base/text-custom-emoji.md), [`textDiff`](https://edm115.github.io/miniproto/reference/telegram/types/base/text-diff.md), [`textEmail`](https://edm115.github.io/miniproto/reference/telegram/types/base/text-email.md), [`textEmpty`](https://edm115.github.io/miniproto/reference/telegram/types/base/text-empty.md), [`textFixed`](https://edm115.github.io/miniproto/reference/telegram/types/base/text-fixed.md), [`textHashtag`](https://edm115.github.io/miniproto/reference/telegram/types/base/text-hashtag.md), [`textImage`](https://edm115.github.io/miniproto/reference/telegram/types/base/text-image.md), [`textItalic`](https://edm115.github.io/miniproto/reference/telegram/types/base/text-italic.md), [`textMarked`](https://edm115.github.io/miniproto/reference/telegram/types/base/text-marked.md), [`textMath`](https://edm115.github.io/miniproto/reference/telegram/types/base/text-math.md), [`textMention`](https://edm115.github.io/miniproto/reference/telegram/types/base/text-mention.md), [`textMentionName`](https://edm115.github.io/miniproto/reference/telegram/types/base/text-mention-name.md), [`textPhone`](https://edm115.github.io/miniproto/reference/telegram/types/base/text-phone.md), [`textPlain`](https://edm115.github.io/miniproto/reference/telegram/types/base/text-plain.md), [`textSpoiler`](https://edm115.github.io/miniproto/reference/telegram/types/base/text-spoiler.md), [`textStrike`](https://edm115.github.io/miniproto/reference/telegram/types/base/text-strike.md), [`textSubscript`](https://edm115.github.io/miniproto/reference/telegram/types/base/text-subscript.md), [`textSuperscript`](https://edm115.github.io/miniproto/reference/telegram/types/base/text-superscript.md), [`textTonAddress`](https://edm115.github.io/miniproto/reference/telegram/types/base/text-ton-address.md), [`textUnderline`](https://edm115.github.io/miniproto/reference/telegram/types/base/text-underline.md), [`textUrl`](https://edm115.github.io/miniproto/reference/telegram/types/base/text-url.md)
- Accepted by: [`inputReplyToMessage`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-reply-to-message.md), [`messageReplyHeader`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-reply-header.md), [`pageBlockAuthorDate`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-block-author-date.md), [`pageBlockBlockquote`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-block-blockquote.md), [`pageBlockBlockquoteBlocks`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-block-blockquote-blocks.md), [`pageBlockDetails`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-block-details.md), [`pageBlockFooter`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-block-footer.md), [`pageBlockHeader`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-block-header.md), [`pageBlockHeading1`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-block-heading1.md), [`pageBlockHeading2`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-block-heading2.md), [`pageBlockHeading3`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-block-heading3.md), [`pageBlockHeading4`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-block-heading4.md), [`pageBlockHeading5`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-block-heading5.md), [`pageBlockHeading6`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-block-heading6.md), [`pageBlockKicker`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-block-kicker.md), [`pageBlockParagraph`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-block-paragraph.md), [`pageBlockPreformatted`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-block-preformatted.md), [`pageBlockPullquote`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-block-pullquote.md), [`pageBlockRelatedArticles`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-block-related-articles.md), [`pageBlockSubheader`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-block-subheader.md), [`pageBlockSubtitle`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-block-subtitle.md), [`pageBlockTable`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-block-table.md), [`pageBlockThinking`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-block-thinking.md), [`pageBlockTitle`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-block-title.md), [`pageButton`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-button.md), [`pageCaption`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-caption.md), [`pageListItemText`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-list-item-text.md), [`pageListOrderedItemText`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-list-ordered-item-text.md), [`pageTableCell`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-table-cell.md), [`textAnchor`](https://edm115.github.io/miniproto/reference/telegram/types/base/text-anchor.md), [`textAutoEmail`](https://edm115.github.io/miniproto/reference/telegram/types/base/text-auto-email.md), [`textAutoPhone`](https://edm115.github.io/miniproto/reference/telegram/types/base/text-auto-phone.md), [`textAutoUrl`](https://edm115.github.io/miniproto/reference/telegram/types/base/text-auto-url.md), [`textBankCard`](https://edm115.github.io/miniproto/reference/telegram/types/base/text-bank-card.md), [`textBold`](https://edm115.github.io/miniproto/reference/telegram/types/base/text-bold.md), [`textBotCommand`](https://edm115.github.io/miniproto/reference/telegram/types/base/text-bot-command.md), [`textButton`](https://edm115.github.io/miniproto/reference/telegram/types/base/text-button.md), [`textCashtag`](https://edm115.github.io/miniproto/reference/telegram/types/base/text-cashtag.md), [`textConcat`](https://edm115.github.io/miniproto/reference/telegram/types/base/text-concat.md), [`textDate`](https://edm115.github.io/miniproto/reference/telegram/types/base/text-date.md), [`textDiff`](https://edm115.github.io/miniproto/reference/telegram/types/base/text-diff.md), [`textEmail`](https://edm115.github.io/miniproto/reference/telegram/types/base/text-email.md), [`textFixed`](https://edm115.github.io/miniproto/reference/telegram/types/base/text-fixed.md), [`textHashtag`](https://edm115.github.io/miniproto/reference/telegram/types/base/text-hashtag.md), [`textItalic`](https://edm115.github.io/miniproto/reference/telegram/types/base/text-italic.md), [`textMarked`](https://edm115.github.io/miniproto/reference/telegram/types/base/text-marked.md), [`textMention`](https://edm115.github.io/miniproto/reference/telegram/types/base/text-mention.md), [`textMentionName`](https://edm115.github.io/miniproto/reference/telegram/types/base/text-mention-name.md), [`textPhone`](https://edm115.github.io/miniproto/reference/telegram/types/base/text-phone.md), [`textSpoiler`](https://edm115.github.io/miniproto/reference/telegram/types/base/text-spoiler.md), [`textStrike`](https://edm115.github.io/miniproto/reference/telegram/types/base/text-strike.md), [`textSubscript`](https://edm115.github.io/miniproto/reference/telegram/types/base/text-subscript.md), [`textSuperscript`](https://edm115.github.io/miniproto/reference/telegram/types/base/text-superscript.md), [`textTonAddress`](https://edm115.github.io/miniproto/reference/telegram/types/base/text-ton-address.md), [`textUnderline`](https://edm115.github.io/miniproto/reference/telegram/types/base/text-underline.md), [`textUrl`](https://edm115.github.io/miniproto/reference/telegram/types/base/text-url.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
