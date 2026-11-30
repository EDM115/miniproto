---
title: "pageBlockPhoto"
description: "No description provided by the pinned schema."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "pageBlockPhoto"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
schema_source: "tdlib"
constructor_id: "0x1759c560"
---

# `pageBlockPhoto`

No description provided by the pinned schema.

## Signature

```tl
pageBlockPhoto#1759c560 flags:# spoiler:flags.1?true photo_id:long caption:PageCaption url:flags.0?string webpage_id:flags.0?long = PageBlock;
```

## Result type

`PageBlock`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — | No description provided by the pinned schema. |
| spoiler | flags.1?true | flags.1 | — | No description provided by the pinned schema. |
| photo_id | long | — | — | No description provided by the pinned schema. |
| caption | PageCaption | — | — | No description provided by the pinned schema. |
| url | flags.0?string | flags.0 | — | No description provided by the pinned schema. |
| webpage_id | flags.0?long | flags.0 | — | No description provided by the pinned schema. |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| spoiler | 1 | Controlled by `flags`; present when this bit is set. |
| url | 0 | Controlled by `flags`; present when this bit is set. |
| webpage_id | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import PageBlockPhoto
```

Public access: `miniproto.raw.types.PageBlockPhoto`.

## Class reference

```python
from miniproto.raw.types import PageBlockPhoto

# Refer to the raw constructor class without constructing it or calling Telegram
constructor_type = PageBlockPhoto
```

## Result family

[`PageBlock`](/reference/telegram/types/results/page-block/)

## Relationships

- Result family: [`PageBlock`](/reference/telegram/types/results/page-block/)
- Related constructors: [`inputPageBlockMap`](/reference/telegram/types/base/input-page-block-map/), [`pageBlockAnchor`](/reference/telegram/types/base/page-block-anchor/), [`pageBlockAudio`](/reference/telegram/types/base/page-block-audio/), [`pageBlockAuthorDate`](/reference/telegram/types/base/page-block-author-date/), [`pageBlockBlockquote`](/reference/telegram/types/base/page-block-blockquote/), [`pageBlockBlockquoteBlocks`](/reference/telegram/types/base/page-block-blockquote-blocks/), [`pageBlockButtonRow`](/reference/telegram/types/base/page-block-button-row/), [`pageBlockChannel`](/reference/telegram/types/base/page-block-channel/), [`pageBlockCollage`](/reference/telegram/types/base/page-block-collage/), [`pageBlockCover`](/reference/telegram/types/base/page-block-cover/), [`pageBlockDetails`](/reference/telegram/types/base/page-block-details/), [`pageBlockDivider`](/reference/telegram/types/base/page-block-divider/), [`pageBlockDocument`](/reference/telegram/types/base/page-block-document/), [`pageBlockEmbed`](/reference/telegram/types/base/page-block-embed/), [`pageBlockEmbedPost`](/reference/telegram/types/base/page-block-embed-post/), [`pageBlockFooter`](/reference/telegram/types/base/page-block-footer/), [`pageBlockHeader`](/reference/telegram/types/base/page-block-header/), [`pageBlockHeading1`](/reference/telegram/types/base/page-block-heading1/), [`pageBlockHeading2`](/reference/telegram/types/base/page-block-heading2/), [`pageBlockHeading3`](/reference/telegram/types/base/page-block-heading3/), [`pageBlockHeading4`](/reference/telegram/types/base/page-block-heading4/), [`pageBlockHeading5`](/reference/telegram/types/base/page-block-heading5/), [`pageBlockHeading6`](/reference/telegram/types/base/page-block-heading6/), [`pageBlockKicker`](/reference/telegram/types/base/page-block-kicker/), [`pageBlockList`](/reference/telegram/types/base/page-block-list/), [`pageBlockMap`](/reference/telegram/types/base/page-block-map/), [`pageBlockMath`](/reference/telegram/types/base/page-block-math/), [`pageBlockOrderedList`](/reference/telegram/types/base/page-block-ordered-list/), [`pageBlockParagraph`](/reference/telegram/types/base/page-block-paragraph/), [`pageBlockPreformatted`](/reference/telegram/types/base/page-block-preformatted/), [`pageBlockPullquote`](/reference/telegram/types/base/page-block-pullquote/), [`pageBlockRelatedArticles`](/reference/telegram/types/base/page-block-related-articles/), [`pageBlockSlideshow`](/reference/telegram/types/base/page-block-slideshow/), [`pageBlockSubheader`](/reference/telegram/types/base/page-block-subheader/), [`pageBlockSubtitle`](/reference/telegram/types/base/page-block-subtitle/), [`pageBlockTable`](/reference/telegram/types/base/page-block-table/), [`pageBlockThinking`](/reference/telegram/types/base/page-block-thinking/), [`pageBlockTitle`](/reference/telegram/types/base/page-block-title/), [`pageBlockUnsupported`](/reference/telegram/types/base/page-block-unsupported/), [`pageBlockVideo`](/reference/telegram/types/base/page-block-video/)
- Accepted by: [`inputRichMessage`](/reference/telegram/types/base/input-rich-message/), [`page`](/reference/telegram/types/base/page/), [`pageBlockBlockquoteBlocks`](/reference/telegram/types/base/page-block-blockquote-blocks/), [`pageBlockCollage`](/reference/telegram/types/base/page-block-collage/), [`pageBlockCover`](/reference/telegram/types/base/page-block-cover/), [`pageBlockDetails`](/reference/telegram/types/base/page-block-details/), [`pageBlockEmbedPost`](/reference/telegram/types/base/page-block-embed-post/), [`pageBlockSlideshow`](/reference/telegram/types/base/page-block-slideshow/), [`pageListItemBlocks`](/reference/telegram/types/base/page-list-item-blocks/), [`pageListOrderedItemBlocks`](/reference/telegram/types/base/page-list-ordered-item-blocks/), [`richMessage`](/reference/telegram/types/base/rich-message/)

## Provenance

- structural source: `tdlib`
- canonical schema: https://raw.githubusercontent.com/tdlib/td/refs/heads/master/td/generate/scheme/telegram_api.tl
- prose merge precedence: TDLib → Telegram Desktop → Core JSON
- source note: Canonical structure is the pinned TDLib telegram_api.tl; Layer 234 comes only from the matching Telegram Desktop end-of-file marker; core.telegram.org inputs enrich documentation and RPC error metadata without overriding structure.

## Source-diff notes

- tdlib_vs_core: changed_count=77; core_only_count=18; overlap_count=2338; tdlib_only_count=307
- tdlib_vs_tdesktop: changed_count=0; overlap_count=2634; tdesktop_only=null; tdlib_only=accessPointRule, bots.setBotSettings, help.configSimple, inputPeerPhotoFileLocationLegacy, inputStickerSetThumbLegacy, invokeWithApnsSecretPrefix, invokeWithBusinessConnectionPrefix, invokeWithGooglePlayIntegrityPrefix, invokeWithReCaptchaPrefix, ipPort, ipPortSecret
