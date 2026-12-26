# messageMediaDocument

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/message-media-document/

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

[`MessageMedia`](https://edm115.github.io/miniproto/reference/telegram/types/results/message-media.md)

## Relationships

- Result family: [`MessageMedia`](https://edm115.github.io/miniproto/reference/telegram/types/results/message-media.md)
- Related constructors: [`messageMediaContact`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-media-contact.md), [`messageMediaDice`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-media-dice.md), [`messageMediaEmpty`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-media-empty.md), [`messageMediaGame`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-media-game.md), [`messageMediaGeo`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-media-geo.md), [`messageMediaGeoLive`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-media-geo-live.md), [`messageMediaGiveaway`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-media-giveaway.md), [`messageMediaGiveawayResults`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-media-giveaway-results.md), [`messageMediaInvoice`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-media-invoice.md), [`messageMediaPaidMedia`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-media-paid-media.md), [`messageMediaPhoto`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-media-photo.md), [`messageMediaPoll`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-media-poll.md), [`messageMediaStory`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-media-story.md), [`messageMediaToDo`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-media-to-do.md), [`messageMediaUnsupported`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-media-unsupported.md), [`messageMediaVenue`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-media-venue.md), [`messageMediaVideoStream`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-media-video-stream.md), [`messageMediaWebPage`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-media-web-page.md), [`messageMediaWidget`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-media-widget.md)
- Accepted by: [`botPreviewMedia`](https://edm115.github.io/miniproto/reference/telegram/types/base/bot-preview-media.md), [`ephemeralMessage`](https://edm115.github.io/miniproto/reference/telegram/types/base/ephemeral-message.md), [`message`](https://edm115.github.io/miniproto/reference/telegram/types/base/message.md), [`messageExtendedMedia`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-extended-media.md), [`messageMediaPoll`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-media-poll.md), [`messageReplyHeader`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-reply-header.md), [`messages.webPagePreview`](https://edm115.github.io/miniproto/reference/telegram/types/messages/web-page-preview.md), [`pollAnswer`](https://edm115.github.io/miniproto/reference/telegram/types/base/poll-answer.md), [`pollResults`](https://edm115.github.io/miniproto/reference/telegram/types/base/poll-results.md), [`sponsoredMessage`](https://edm115.github.io/miniproto/reference/telegram/types/base/sponsored-message.md), [`starsTransaction`](https://edm115.github.io/miniproto/reference/telegram/types/base/stars-transaction.md), [`storyItem`](https://edm115.github.io/miniproto/reference/telegram/types/base/story-item.md), [`updateServiceNotification`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-service-notification.md), [`updateShortSentMessage`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-short-sent-message.md)
- Returned by: [`messages.uploadImportedMedia()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/upload-imported-media.md), [`messages.uploadMedia()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/upload-media.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
