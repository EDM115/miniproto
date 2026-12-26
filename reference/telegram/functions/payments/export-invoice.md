# payments.exportInvoice()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/payments/export-invoice/

## Signature

```tl
payments.exportInvoice#0f91b065 invoice_media:InputMedia = payments.ExportedInvoice;
```

## Result type

`payments.ExportedInvoice`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| invoice_media | InputMedia | — | — |  |

## Python binding

```python
from miniproto.raw.functions import PaymentsExportInvoice
```

Public access: `miniproto.raw.functions.PaymentsExportInvoice`.

## Result family

[`payments.ExportedInvoice`](https://edm115.github.io/miniproto/reference/telegram/types/results/payments-exported-invoice.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-invalid.md) | The `connection_id` passed to the wrapping [invokeWithBusinessConnection](https://core.telegram.org/api/business) call is invalid. |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`CURRENCY_TOTAL_AMOUNT_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/currency-total-amount-invalid.md) | The total amount of all prices is invalid. |
| 400 | [`INVOICE_PAYLOAD_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/invoice-payload-invalid.md) | The specified invoice payload is invalid. |
| 400 | [`MEDIA_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/media-invalid.md) | Media invalid. |
| 400 | [`PAYMENT_PROVIDER_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/payment-provider-invalid.md) | The specified payment provider is invalid. |
| 400 | [`STARS_INVOICE_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/stars-invoice-invalid.md) | The specified Telegram Star invoice is invalid. |
| 400 | [`USER_BOT_REQUIRED`](https://edm115.github.io/miniproto/reference/telegram/errors/user-bot-required.md) | This method can only be called by a bot. |
| 400 | [`WEBDOCUMENT_MIME_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/webdocument-mime-invalid.md) | Invalid webdocument mime type provided. |
| 400 | [`WEBDOCUMENT_URL_EMPTY`](https://edm115.github.io/miniproto/reference/telegram/errors/webdocument-url-empty.md) | The passed web document URL is empty. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

[`InputMedia`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-media.md)
Known selected constructors: [`inputMediaContact`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-media-contact.md), [`inputMediaDice`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-media-dice.md), [`inputMediaDocument`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-media-document.md), [`inputMediaDocumentExternal`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-media-document-external.md), [`inputMediaEmpty`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-media-empty.md), [`inputMediaGame`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-media-game.md), [`inputMediaGeoLive`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-media-geo-live.md), [`inputMediaGeoPoint`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-media-geo-point.md), [`inputMediaInvoice`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-media-invoice.md), [`inputMediaPaidMedia`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-media-paid-media.md), [`inputMediaPhoto`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-media-photo.md), [`inputMediaPhotoExternal`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-media-photo-external.md), [`inputMediaPoll`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-media-poll.md), [`inputMediaStakeDice`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-media-stake-dice.md), [`inputMediaStory`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-media-story.md), [`inputMediaTodo`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-media-todo.md), [`inputMediaUploadedDocument`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-media-uploaded-document.md), [`inputMediaUploadedPhoto`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-media-uploaded-photo.md), [`inputMediaVenue`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-media-venue.md), [`inputMediaWebPage`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-media-web-page.md), [`inputMediaWidget`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-media-widget.md), [`inputMediaWidgetId`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-media-widget-id.md)

## Returned types

[`payments.ExportedInvoice`](https://edm115.github.io/miniproto/reference/telegram/types/results/payments-exported-invoice.md)
Known selected constructors: [`payments.exportedInvoice`](https://edm115.github.io/miniproto/reference/telegram/types/payments/exported-invoice.md)

## Related methods

[`bots.addPreviewMedia()`](https://edm115.github.io/miniproto/reference/telegram/functions/bots/add-preview-media.md), [`bots.deletePreviewMedia()`](https://edm115.github.io/miniproto/reference/telegram/functions/bots/delete-preview-media.md), [`bots.editPreviewMedia()`](https://edm115.github.io/miniproto/reference/telegram/functions/bots/edit-preview-media.md), [`bots.reorderPreviewMedias()`](https://edm115.github.io/miniproto/reference/telegram/functions/bots/reorder-preview-medias.md), [`ephemeral.editMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/ephemeral/edit-message.md), [`ephemeral.sendMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/ephemeral/send-message.md), [`messages.editInlineBotMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/edit-inline-bot-message.md), [`messages.editMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/edit-message.md), [`messages.saveDraft()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/save-draft.md), [`messages.sendMedia()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-media.md), [`messages.uploadImportedMedia()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/upload-imported-media.md), [`messages.uploadMedia()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/upload-media.md), [`stories.editStory()`](https://edm115.github.io/miniproto/reference/telegram/functions/stories/edit-story.md), [`stories.sendStory()`](https://edm115.github.io/miniproto/reference/telegram/functions/stories/send-story.md)

## Availability evidence

- bot only
- business supported

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
