---
title: "textButton"
description: "Telegram type textButton returning RichText."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "textButton"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0xafc79cd6"
---

## Signature

```tl
textButton#afc79cd6 flags:# text:RichText type:InlineButtonType style:flags.0?RichButtonStyle = RichText;
```

## Result type

`RichText`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| text | RichText | — | — |  |
| type | InlineButtonType | — | — |  |
| style | flags.0?RichButtonStyle | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| style | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import TextButton
```

Public access: `miniproto.raw.types.TextButton`.

## Result family

[`RichText`](/reference/telegram/types/results/rich-text/)

## Relationships

- Result family: [`RichText`](/reference/telegram/types/results/rich-text/)
- Related constructors: [`textAnchor`](/reference/telegram/types/base/text-anchor/), [`textAutoEmail`](/reference/telegram/types/base/text-auto-email/), [`textAutoPhone`](/reference/telegram/types/base/text-auto-phone/), [`textAutoUrl`](/reference/telegram/types/base/text-auto-url/), [`textBankCard`](/reference/telegram/types/base/text-bank-card/), [`textBold`](/reference/telegram/types/base/text-bold/), [`textBotCommand`](/reference/telegram/types/base/text-bot-command/), [`textCashtag`](/reference/telegram/types/base/text-cashtag/), [`textConcat`](/reference/telegram/types/base/text-concat/), [`textCustomEmoji`](/reference/telegram/types/base/text-custom-emoji/), [`textDate`](/reference/telegram/types/base/text-date/), [`textDiff`](/reference/telegram/types/base/text-diff/), [`textEmail`](/reference/telegram/types/base/text-email/), [`textEmpty`](/reference/telegram/types/base/text-empty/), [`textFixed`](/reference/telegram/types/base/text-fixed/), [`textHashtag`](/reference/telegram/types/base/text-hashtag/), [`textImage`](/reference/telegram/types/base/text-image/), [`textItalic`](/reference/telegram/types/base/text-italic/), [`textMarked`](/reference/telegram/types/base/text-marked/), [`textMath`](/reference/telegram/types/base/text-math/), [`textMention`](/reference/telegram/types/base/text-mention/), [`textMentionName`](/reference/telegram/types/base/text-mention-name/), [`textPhone`](/reference/telegram/types/base/text-phone/), [`textPlain`](/reference/telegram/types/base/text-plain/), [`textSpoiler`](/reference/telegram/types/base/text-spoiler/), [`textStrike`](/reference/telegram/types/base/text-strike/), [`textSubscript`](/reference/telegram/types/base/text-subscript/), [`textSuperscript`](/reference/telegram/types/base/text-superscript/), [`textTonAddress`](/reference/telegram/types/base/text-ton-address/), [`textUnderline`](/reference/telegram/types/base/text-underline/), [`textUrl`](/reference/telegram/types/base/text-url/)
- Accepted by: [`inputReplyToMessage`](/reference/telegram/types/base/input-reply-to-message/), [`messageReplyHeader`](/reference/telegram/types/base/message-reply-header/), [`pageBlockAuthorDate`](/reference/telegram/types/base/page-block-author-date/), [`pageBlockBlockquote`](/reference/telegram/types/base/page-block-blockquote/), [`pageBlockBlockquoteBlocks`](/reference/telegram/types/base/page-block-blockquote-blocks/), [`pageBlockDetails`](/reference/telegram/types/base/page-block-details/), [`pageBlockFooter`](/reference/telegram/types/base/page-block-footer/), [`pageBlockHeader`](/reference/telegram/types/base/page-block-header/), [`pageBlockHeading1`](/reference/telegram/types/base/page-block-heading1/), [`pageBlockHeading2`](/reference/telegram/types/base/page-block-heading2/), [`pageBlockHeading3`](/reference/telegram/types/base/page-block-heading3/), [`pageBlockHeading4`](/reference/telegram/types/base/page-block-heading4/), [`pageBlockHeading5`](/reference/telegram/types/base/page-block-heading5/), [`pageBlockHeading6`](/reference/telegram/types/base/page-block-heading6/), [`pageBlockKicker`](/reference/telegram/types/base/page-block-kicker/), [`pageBlockParagraph`](/reference/telegram/types/base/page-block-paragraph/), [`pageBlockPreformatted`](/reference/telegram/types/base/page-block-preformatted/), [`pageBlockPullquote`](/reference/telegram/types/base/page-block-pullquote/), [`pageBlockRelatedArticles`](/reference/telegram/types/base/page-block-related-articles/), [`pageBlockSubheader`](/reference/telegram/types/base/page-block-subheader/), [`pageBlockSubtitle`](/reference/telegram/types/base/page-block-subtitle/), [`pageBlockTable`](/reference/telegram/types/base/page-block-table/), [`pageBlockThinking`](/reference/telegram/types/base/page-block-thinking/), [`pageBlockTitle`](/reference/telegram/types/base/page-block-title/), [`pageButton`](/reference/telegram/types/base/page-button/), [`pageCaption`](/reference/telegram/types/base/page-caption/), [`pageListItemText`](/reference/telegram/types/base/page-list-item-text/), [`pageListOrderedItemText`](/reference/telegram/types/base/page-list-ordered-item-text/), [`pageTableCell`](/reference/telegram/types/base/page-table-cell/), [`textAnchor`](/reference/telegram/types/base/text-anchor/), [`textAutoEmail`](/reference/telegram/types/base/text-auto-email/), [`textAutoPhone`](/reference/telegram/types/base/text-auto-phone/), [`textAutoUrl`](/reference/telegram/types/base/text-auto-url/), [`textBankCard`](/reference/telegram/types/base/text-bank-card/), [`textBold`](/reference/telegram/types/base/text-bold/), [`textBotCommand`](/reference/telegram/types/base/text-bot-command/), [`textButton`](/reference/telegram/types/base/text-button/), [`textCashtag`](/reference/telegram/types/base/text-cashtag/), [`textConcat`](/reference/telegram/types/base/text-concat/), [`textDate`](/reference/telegram/types/base/text-date/), [`textDiff`](/reference/telegram/types/base/text-diff/), [`textEmail`](/reference/telegram/types/base/text-email/), [`textFixed`](/reference/telegram/types/base/text-fixed/), [`textHashtag`](/reference/telegram/types/base/text-hashtag/), [`textItalic`](/reference/telegram/types/base/text-italic/), [`textMarked`](/reference/telegram/types/base/text-marked/), [`textMention`](/reference/telegram/types/base/text-mention/), [`textMentionName`](/reference/telegram/types/base/text-mention-name/), [`textPhone`](/reference/telegram/types/base/text-phone/), [`textSpoiler`](/reference/telegram/types/base/text-spoiler/), [`textStrike`](/reference/telegram/types/base/text-strike/), [`textSubscript`](/reference/telegram/types/base/text-subscript/), [`textSuperscript`](/reference/telegram/types/base/text-superscript/), [`textTonAddress`](/reference/telegram/types/base/text-ton-address/), [`textUnderline`](/reference/telegram/types/base/text-underline/), [`textUrl`](/reference/telegram/types/base/text-url/)

[Schema sources](/reference/telegram/#provenance)
