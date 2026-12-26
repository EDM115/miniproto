# messageMediaGiveaway

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/message-media-giveaway/

## Signature

```tl
messageMediaGiveaway#aa073beb flags:# only_new_subscribers:flags.0?true winners_are_visible:flags.2?true channels:Vector<long> countries_iso2:flags.1?Vector<string> prize_description:flags.3?string quantity:int months:flags.4?int stars:flags.5?long until_date:int = MessageMedia;
```

## Result type

`MessageMedia`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| only_new_subscribers | flags.0?true | flags.0 | — |  |
| winners_are_visible | flags.2?true | flags.2 | — |  |
| channels | Vector<long> | — | — |  |
| countries_iso2 | flags.1?Vector<string> | flags.1 | — |  |
| prize_description | flags.3?string | flags.3 | — |  |
| quantity | int | — | — |  |
| months | flags.4?int | flags.4 | — |  |
| stars | flags.5?long | flags.5 | — |  |
| until_date | int | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| only_new_subscribers | 0 | Controlled by `flags`; present when this bit is set. |
| winners_are_visible | 2 | Controlled by `flags`; present when this bit is set. |
| countries_iso2 | 1 | Controlled by `flags`; present when this bit is set. |
| prize_description | 3 | Controlled by `flags`; present when this bit is set. |
| months | 4 | Controlled by `flags`; present when this bit is set. |
| stars | 5 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import MessageMediaGiveaway
```

Public access: `miniproto.raw.types.MessageMediaGiveaway`.

## Result family

[`MessageMedia`](https://edm115.github.io/miniproto/reference/telegram/types/results/message-media.md)

## Relationships

- Result family: [`MessageMedia`](https://edm115.github.io/miniproto/reference/telegram/types/results/message-media.md)
- Related constructors: [`messageMediaContact`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-media-contact.md), [`messageMediaDice`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-media-dice.md), [`messageMediaDocument`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-media-document.md), [`messageMediaEmpty`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-media-empty.md), [`messageMediaGame`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-media-game.md), [`messageMediaGeo`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-media-geo.md), [`messageMediaGeoLive`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-media-geo-live.md), [`messageMediaGiveawayResults`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-media-giveaway-results.md), [`messageMediaInvoice`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-media-invoice.md), [`messageMediaPaidMedia`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-media-paid-media.md), [`messageMediaPhoto`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-media-photo.md), [`messageMediaPoll`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-media-poll.md), [`messageMediaStory`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-media-story.md), [`messageMediaToDo`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-media-to-do.md), [`messageMediaUnsupported`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-media-unsupported.md), [`messageMediaVenue`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-media-venue.md), [`messageMediaVideoStream`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-media-video-stream.md), [`messageMediaWebPage`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-media-web-page.md), [`messageMediaWidget`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-media-widget.md)
- Accepted by: [`botPreviewMedia`](https://edm115.github.io/miniproto/reference/telegram/types/base/bot-preview-media.md), [`ephemeralMessage`](https://edm115.github.io/miniproto/reference/telegram/types/base/ephemeral-message.md), [`message`](https://edm115.github.io/miniproto/reference/telegram/types/base/message.md), [`messageExtendedMedia`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-extended-media.md), [`messageMediaPoll`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-media-poll.md), [`messageReplyHeader`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-reply-header.md), [`messages.webPagePreview`](https://edm115.github.io/miniproto/reference/telegram/types/messages/web-page-preview.md), [`pollAnswer`](https://edm115.github.io/miniproto/reference/telegram/types/base/poll-answer.md), [`pollResults`](https://edm115.github.io/miniproto/reference/telegram/types/base/poll-results.md), [`sponsoredMessage`](https://edm115.github.io/miniproto/reference/telegram/types/base/sponsored-message.md), [`starsTransaction`](https://edm115.github.io/miniproto/reference/telegram/types/base/stars-transaction.md), [`storyItem`](https://edm115.github.io/miniproto/reference/telegram/types/base/story-item.md), [`updateServiceNotification`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-service-notification.md), [`updateShortSentMessage`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-short-sent-message.md)
- Returned by: [`messages.uploadImportedMedia()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/upload-imported-media.md), [`messages.uploadMedia()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/upload-media.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
