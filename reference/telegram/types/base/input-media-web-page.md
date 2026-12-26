# inputMediaWebPage

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/input-media-web-page/

## Signature

```tl
inputMediaWebPage#c21b8849 flags:# force_large_media:flags.0?true force_small_media:flags.1?true optional:flags.2?true url:string = InputMedia;
```

## Result type

`InputMedia`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| force_large_media | flags.0?true | flags.0 | — |  |
| force_small_media | flags.1?true | flags.1 | — |  |
| optional | flags.2?true | flags.2 | — |  |
| url | string | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| force_large_media | 0 | Controlled by `flags`; present when this bit is set. |
| force_small_media | 1 | Controlled by `flags`; present when this bit is set. |
| optional | 2 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import InputMediaWebPage
```

Public access: `miniproto.raw.types.InputMediaWebPage`.

## Result family

[`InputMedia`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-media.md)

## Relationships

- Result family: [`InputMedia`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-media.md)
- Related constructors: [`inputMediaContact`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-media-contact.md), [`inputMediaDice`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-media-dice.md), [`inputMediaDocument`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-media-document.md), [`inputMediaDocumentExternal`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-media-document-external.md), [`inputMediaEmpty`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-media-empty.md), [`inputMediaGame`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-media-game.md), [`inputMediaGeoLive`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-media-geo-live.md), [`inputMediaGeoPoint`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-media-geo-point.md), [`inputMediaInvoice`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-media-invoice.md), [`inputMediaPaidMedia`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-media-paid-media.md), [`inputMediaPhoto`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-media-photo.md), [`inputMediaPhotoExternal`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-media-photo-external.md), [`inputMediaPoll`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-media-poll.md), [`inputMediaStakeDice`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-media-stake-dice.md), [`inputMediaStory`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-media-story.md), [`inputMediaTodo`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-media-todo.md), [`inputMediaUploadedDocument`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-media-uploaded-document.md), [`inputMediaUploadedPhoto`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-media-uploaded-photo.md), [`inputMediaVenue`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-media-venue.md), [`inputMediaWidget`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-media-widget.md), [`inputMediaWidgetId`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-media-widget-id.md)
- Accepted by: [`bots.addPreviewMedia()`](https://edm115.github.io/miniproto/reference/telegram/functions/bots/add-preview-media.md), [`bots.deletePreviewMedia()`](https://edm115.github.io/miniproto/reference/telegram/functions/bots/delete-preview-media.md), [`bots.editPreviewMedia()`](https://edm115.github.io/miniproto/reference/telegram/functions/bots/edit-preview-media.md), [`bots.reorderPreviewMedias()`](https://edm115.github.io/miniproto/reference/telegram/functions/bots/reorder-preview-medias.md), [`ephemeral.editMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/ephemeral/edit-message.md), [`ephemeral.sendMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/ephemeral/send-message.md), [`messages.editInlineBotMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/edit-inline-bot-message.md), [`messages.editMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/edit-message.md), [`messages.saveDraft()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/save-draft.md), [`messages.sendMedia()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-media.md), [`messages.uploadImportedMedia()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/upload-imported-media.md), [`messages.uploadMedia()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/upload-media.md), [`payments.exportInvoice()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/export-invoice.md), [`stories.editStory()`](https://edm115.github.io/miniproto/reference/telegram/functions/stories/edit-story.md), [`stories.sendStory()`](https://edm115.github.io/miniproto/reference/telegram/functions/stories/send-story.md), [`draftMessage`](https://edm115.github.io/miniproto/reference/telegram/types/base/draft-message.md), [`inputMediaInvoice`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-media-invoice.md), [`inputMediaPaidMedia`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-media-paid-media.md), [`inputMediaPoll`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-media-poll.md), [`inputPollAnswer`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-poll-answer.md), [`inputSingleMedia`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-single-media.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
