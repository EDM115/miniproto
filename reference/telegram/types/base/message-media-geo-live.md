# messageMediaGeoLive

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/message-media-geo-live/

## Signature

```tl
messageMediaGeoLive#b940c666 flags:# geo:GeoPoint heading:flags.0?int period:int proximity_notification_radius:flags.1?int = MessageMedia;
```

## Result type

`MessageMedia`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| geo | GeoPoint | — | — |  |
| heading | flags.0?int | flags.0 | — |  |
| period | int | — | — |  |
| proximity_notification_radius | flags.1?int | flags.1 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| heading | 0 | Controlled by `flags`; present when this bit is set. |
| proximity_notification_radius | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import MessageMediaGeoLive
```

Public access: `miniproto.raw.types.MessageMediaGeoLive`.

## Result family

[`MessageMedia`](https://edm115.github.io/miniproto/reference/telegram/types/results/message-media.md)

## Relationships

- Result family: [`MessageMedia`](https://edm115.github.io/miniproto/reference/telegram/types/results/message-media.md)
- Related constructors: [`messageMediaContact`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-media-contact.md), [`messageMediaDice`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-media-dice.md), [`messageMediaDocument`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-media-document.md), [`messageMediaEmpty`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-media-empty.md), [`messageMediaGame`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-media-game.md), [`messageMediaGeo`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-media-geo.md), [`messageMediaGiveaway`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-media-giveaway.md), [`messageMediaGiveawayResults`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-media-giveaway-results.md), [`messageMediaInvoice`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-media-invoice.md), [`messageMediaPaidMedia`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-media-paid-media.md), [`messageMediaPhoto`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-media-photo.md), [`messageMediaPoll`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-media-poll.md), [`messageMediaStory`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-media-story.md), [`messageMediaToDo`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-media-to-do.md), [`messageMediaUnsupported`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-media-unsupported.md), [`messageMediaVenue`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-media-venue.md), [`messageMediaVideoStream`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-media-video-stream.md), [`messageMediaWebPage`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-media-web-page.md), [`messageMediaWidget`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-media-widget.md)
- Accepted by: [`botPreviewMedia`](https://edm115.github.io/miniproto/reference/telegram/types/base/bot-preview-media.md), [`ephemeralMessage`](https://edm115.github.io/miniproto/reference/telegram/types/base/ephemeral-message.md), [`message`](https://edm115.github.io/miniproto/reference/telegram/types/base/message.md), [`messageExtendedMedia`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-extended-media.md), [`messageMediaPoll`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-media-poll.md), [`messageReplyHeader`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-reply-header.md), [`messages.webPagePreview`](https://edm115.github.io/miniproto/reference/telegram/types/messages/web-page-preview.md), [`pollAnswer`](https://edm115.github.io/miniproto/reference/telegram/types/base/poll-answer.md), [`pollResults`](https://edm115.github.io/miniproto/reference/telegram/types/base/poll-results.md), [`sponsoredMessage`](https://edm115.github.io/miniproto/reference/telegram/types/base/sponsored-message.md), [`starsTransaction`](https://edm115.github.io/miniproto/reference/telegram/types/base/stars-transaction.md), [`storyItem`](https://edm115.github.io/miniproto/reference/telegram/types/base/story-item.md), [`updateServiceNotification`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-service-notification.md), [`updateShortSentMessage`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-short-sent-message.md)
- Returned by: [`messages.uploadImportedMedia()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/upload-imported-media.md), [`messages.uploadMedia()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/upload-media.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
