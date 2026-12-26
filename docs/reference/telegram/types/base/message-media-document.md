---
title: "messageMediaDocument"
description: "Telegram type messageMediaDocument returning MessageMedia."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "messageMediaDocument"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x52d8ccd9"
---

## Signature

```tl
messageMediaDocument#52d8ccd9 flags:# nopremium:flags.3?true spoiler:flags.4?true video:flags.6?true round:flags.7?true voice:flags.8?true document:flags.0?Document alt_documents:flags.5?Vector<Document> video_cover:flags.9?Photo video_timestamp:flags.10?int ttl_seconds:flags.2?int = MessageMedia;
```

## Result type

`MessageMedia`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| nopremium | flags.3?true | flags.3 | — |  |
| spoiler | flags.4?true | flags.4 | — |  |
| video | flags.6?true | flags.6 | — |  |
| round | flags.7?true | flags.7 | — |  |
| voice | flags.8?true | flags.8 | — |  |
| document | flags.0?Document | flags.0 | — |  |
| alt_documents | flags.5?Vector<Document> | flags.5 | — |  |
| video_cover | flags.9?Photo | flags.9 | — |  |
| video_timestamp | flags.10?int | flags.10 | — |  |
| ttl_seconds | flags.2?int | flags.2 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| nopremium | 3 | Controlled by `flags`; present when this bit is set. |
| spoiler | 4 | Controlled by `flags`; present when this bit is set. |
| video | 6 | Controlled by `flags`; present when this bit is set. |
| round | 7 | Controlled by `flags`; present when this bit is set. |
| voice | 8 | Controlled by `flags`; present when this bit is set. |
| document | 0 | Controlled by `flags`; present when this bit is set. |
| alt_documents | 5 | Controlled by `flags`; present when this bit is set. |
| video_cover | 9 | Controlled by `flags`; present when this bit is set. |
| video_timestamp | 10 | Controlled by `flags`; present when this bit is set. |
| ttl_seconds | 2 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import MessageMediaDocument
```

Public access: `miniproto.raw.types.MessageMediaDocument`.

## Result family

[`MessageMedia`](/reference/telegram/types/results/message-media/)

## Relationships

- Result family: [`MessageMedia`](/reference/telegram/types/results/message-media/)
- Related constructors: [`messageMediaContact`](/reference/telegram/types/base/message-media-contact/), [`messageMediaDice`](/reference/telegram/types/base/message-media-dice/), [`messageMediaEmpty`](/reference/telegram/types/base/message-media-empty/), [`messageMediaGame`](/reference/telegram/types/base/message-media-game/), [`messageMediaGeo`](/reference/telegram/types/base/message-media-geo/), [`messageMediaGeoLive`](/reference/telegram/types/base/message-media-geo-live/), [`messageMediaGiveaway`](/reference/telegram/types/base/message-media-giveaway/), [`messageMediaGiveawayResults`](/reference/telegram/types/base/message-media-giveaway-results/), [`messageMediaInvoice`](/reference/telegram/types/base/message-media-invoice/), [`messageMediaPaidMedia`](/reference/telegram/types/base/message-media-paid-media/), [`messageMediaPhoto`](/reference/telegram/types/base/message-media-photo/), [`messageMediaPoll`](/reference/telegram/types/base/message-media-poll/), [`messageMediaStory`](/reference/telegram/types/base/message-media-story/), [`messageMediaToDo`](/reference/telegram/types/base/message-media-to-do/), [`messageMediaUnsupported`](/reference/telegram/types/base/message-media-unsupported/), [`messageMediaVenue`](/reference/telegram/types/base/message-media-venue/), [`messageMediaVideoStream`](/reference/telegram/types/base/message-media-video-stream/), [`messageMediaWebPage`](/reference/telegram/types/base/message-media-web-page/), [`messageMediaWidget`](/reference/telegram/types/base/message-media-widget/)
- Accepted by: [`botPreviewMedia`](/reference/telegram/types/base/bot-preview-media/), [`ephemeralMessage`](/reference/telegram/types/base/ephemeral-message/), [`message`](/reference/telegram/types/base/message/), [`messageExtendedMedia`](/reference/telegram/types/base/message-extended-media/), [`messageMediaPoll`](/reference/telegram/types/base/message-media-poll/), [`messageReplyHeader`](/reference/telegram/types/base/message-reply-header/), [`messages.webPagePreview`](/reference/telegram/types/messages/web-page-preview/), [`pollAnswer`](/reference/telegram/types/base/poll-answer/), [`pollResults`](/reference/telegram/types/base/poll-results/), [`sponsoredMessage`](/reference/telegram/types/base/sponsored-message/), [`starsTransaction`](/reference/telegram/types/base/stars-transaction/), [`storyItem`](/reference/telegram/types/base/story-item/), [`updateServiceNotification`](/reference/telegram/types/base/update-service-notification/), [`updateShortSentMessage`](/reference/telegram/types/base/update-short-sent-message/)
- Returned by: [`messages.uploadImportedMedia()`](/reference/telegram/functions/messages/upload-imported-media/), [`messages.uploadMedia()`](/reference/telegram/functions/messages/upload-media/)

[Schema sources](/reference/telegram/#provenance)
