# BUSINESS_CONNECTION_INVALID

Source: https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-invalid/

The `connection_id` passed to the wrapping [invokeWithBusinessConnection](https://core.telegram.org/api/business) call is invalid.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`account.setGlobalPrivacySettings()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/set-global-privacy-settings.md), [`account.updateProfile()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/update-profile.md), [`messages.deleteMessages()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/delete-messages.md), [`messages.editMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/edit-message.md), [`messages.readHistory()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/read-history.md), [`messages.sendMedia()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-media.md), [`messages.sendMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-message.md), [`messages.sendMultiMedia()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-multi-media.md), [`messages.setTyping()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/set-typing.md), [`messages.updatePinnedMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/update-pinned-message.md), [`payments.convertStarGift()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/convert-star-gift.md), [`payments.exportInvoice()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/export-invoice.md), [`payments.getPaymentForm()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/get-payment-form.md), [`payments.getSavedStarGifts()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/get-saved-star-gifts.md), [`payments.getStarsStatus()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/get-stars-status.md), [`payments.sendStarsForm()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/send-stars-form.md), [`payments.transferStarGift()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/transfer-star-gift.md), [`payments.upgradeStarGift()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/upgrade-star-gift.md), [`stories.deleteStories()`](https://edm115.github.io/miniproto/reference/telegram/functions/stories/delete-stories.md)

## Python error class

```python
from miniproto.errors import BusinessConnectionInvalid
```

Public access: `miniproto.errors.BusinessConnectionInvalid`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
