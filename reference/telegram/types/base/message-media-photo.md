# messageMediaPhoto

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/message-media-photo/

## Signature

```tl
messageMediaPhoto#e216eb63 flags:# spoiler:flags.3?true live_photo:flags.4?true photo:flags.0?Photo ttl_seconds:flags.2?int video:flags.4?Document = MessageMedia;
```

## Result type

`MessageMedia`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| spoiler | flags.3?true | flags.3 | — |  |
| live_photo | flags.4?true | flags.4 | — |  |
| photo | flags.0?Photo | flags.0 | — |  |
| ttl_seconds | flags.2?int | flags.2 | — |  |
| video | flags.4?Document | flags.4 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| spoiler | 3 | Controlled by `flags`; present when this bit is set. |
| live_photo | 4 | Controlled by `flags`; present when this bit is set. |
| photo | 0 | Controlled by `flags`; present when this bit is set. |
| ttl_seconds | 2 | Controlled by `flags`; present when this bit is set. |
| video | 4 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import MessageMediaPhoto
```

Public access: `miniproto.raw.types.MessageMediaPhoto`.

## Result family

[`MessageMedia`](https://edm115.github.io/miniproto/reference/telegram/types/results/message-media.md)

## Relationships

- Result family: [`MessageMedia`](https://edm115.github.io/miniproto/reference/telegram/types/results/message-media.md)
- Related constructors: [`messageMediaContact`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-media-contact.md), [`messageMediaDice`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-media-dice.md), [`messageMediaDocument`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-media-document.md), [`messageMediaEmpty`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-media-empty.md), [`messageMediaGame`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-media-game.md), [`messageMediaGeo`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-media-geo.md), [`messageMediaGeoLive`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-media-geo-live.md), [`messageMediaGiveaway`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-media-giveaway.md), [`messageMediaGiveawayResults`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-media-giveaway-results.md), [`messageMediaInvoice`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-media-invoice.md), [`messageMediaPaidMedia`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-media-paid-media.md), [`messageMediaPoll`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-media-poll.md), [`messageMediaStory`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-media-story.md), [`messageMediaToDo`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-media-to-do.md), [`messageMediaUnsupported`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-media-unsupported.md), [`messageMediaVenue`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-media-venue.md), [`messageMediaVideoStream`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-media-video-stream.md), [`messageMediaWebPage`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-media-web-page.md), [`messageMediaWidget`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-media-widget.md)
- Accepted by: [`botPreviewMedia`](https://edm115.github.io/miniproto/reference/telegram/types/base/bot-preview-media.md), [`ephemeralMessage`](https://edm115.github.io/miniproto/reference/telegram/types/base/ephemeral-message.md), [`message`](https://edm115.github.io/miniproto/reference/telegram/types/base/message.md), [`messageExtendedMedia`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-extended-media.md), [`messageMediaPoll`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-media-poll.md), [`messageReplyHeader`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-reply-header.md), [`messages.webPagePreview`](https://edm115.github.io/miniproto/reference/telegram/types/messages/web-page-preview.md), [`pollAnswer`](https://edm115.github.io/miniproto/reference/telegram/types/base/poll-answer.md), [`pollResults`](https://edm115.github.io/miniproto/reference/telegram/types/base/poll-results.md), [`sponsoredMessage`](https://edm115.github.io/miniproto/reference/telegram/types/base/sponsored-message.md), [`starsTransaction`](https://edm115.github.io/miniproto/reference/telegram/types/base/stars-transaction.md), [`storyItem`](https://edm115.github.io/miniproto/reference/telegram/types/base/story-item.md), [`updateServiceNotification`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-service-notification.md), [`updateShortSentMessage`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-short-sent-message.md)
- Returned by: [`messages.uploadImportedMedia()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/upload-imported-media.md), [`messages.uploadMedia()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/upload-media.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
