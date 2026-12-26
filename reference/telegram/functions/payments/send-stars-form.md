# payments.sendStarsForm()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/payments/send-stars-form/

## Signature

```tl
payments.sendStarsForm#7998c914 form_id:long invoice:InputInvoice = payments.PaymentResult;
```

## Result type

`payments.PaymentResult`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| form_id | long | — | — |  |
| invoice | InputInvoice | — | — |  |

## Python binding

```python
from miniproto.raw.functions import PaymentsSendStarsForm
```

Public access: `miniproto.raw.functions.PaymentsSendStarsForm`.

## Result family

[`payments.PaymentResult`](https://edm115.github.io/miniproto/reference/telegram/types/results/payments-payment-result.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BALANCE_TOO_LOW`](https://edm115.github.io/miniproto/reference/telegram/errors/balance-too-low.md) | The transaction cannot be completed because the current [Telegram Stars balance](https://core.telegram.org/api/stars) is too low. |
| 400 | [`BOT_INVOICE_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/bot-invoice-invalid.md) | The specified invoice is invalid. |
| 400 | [`BUSINESS_CONNECTION_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-invalid.md) | The `connection_id` passed to the wrapping [invokeWithBusinessConnection](https://core.telegram.org/api/business) call is invalid. |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`FORM_EXPIRED`](https://edm115.github.io/miniproto/reference/telegram/errors/form-expired.md) | The form was generated more than 10 minutes ago and has expired, please re-generate it using [payments.getPaymentForm](https://core.telegram.org/method/payments.getPaymentForm) and pass the new `form_id`. |
| 400 | [`FORM_ID_EMPTY`](https://edm115.github.io/miniproto/reference/telegram/errors/form-id-empty.md) | The specified form ID is empty. |
| 400 | [`FORM_SUBMIT_DUPLICATE`](https://edm115.github.io/miniproto/reference/telegram/errors/form-submit-duplicate.md) | The same payment form was already submitted.  . |
| 400 | [`FORM_UNSUPPORTED`](https://edm115.github.io/miniproto/reference/telegram/errors/form-unsupported.md) | Please update your client. |
| 400 | [`GIFT_STARS_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/gift-stars-invalid.md) | The specified amount of stars is invalid. |
| 400 | [`MEDIA_ALREADY_PAID`](https://edm115.github.io/miniproto/reference/telegram/errors/media-already-paid.md) | You already paid for the specified media. |
| 400 | [`MONTH_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/month-invalid.md) | The number of months specified in inputInvoicePremiumGiftStars.months is invalid. |
| 400 | [`PEER_ID_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/peer-id-invalid.md) | The provided peer id is invalid. |
| 400 | [`PURPOSE_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/purpose-invalid.md) | The specified payment purpose is invalid. |
| 400 | [`STARGIFT_ALREADY_UPGRADED`](https://edm115.github.io/miniproto/reference/telegram/errors/stargift-already-upgraded.md) | The specified gift was already upgraded to a collectible gift. |
| 400 | [`STARGIFT_NOT_FOUND`](https://edm115.github.io/miniproto/reference/telegram/errors/stargift-not-found.md) | The specified gift was not found. |
| 400 | [`STARGIFT_OWNER_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/stargift-owner-invalid.md) | You cannot transfer or sell a gift owned by another user. |
| 400 | [`STARGIFT_SLUG_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/stargift-slug-invalid.md) | The specified gift slug is invalid. |
| 400 | [`STARGIFT_USAGE_LIMITED`](https://edm115.github.io/miniproto/reference/telegram/errors/stargift-usage-limited.md) | The gift is sold out. |
| 400 | [`STARGIFT_USER_USAGE_LIMITED`](https://edm115.github.io/miniproto/reference/telegram/errors/stargift-user-usage-limited.md) | You've reached the starGift.limited_per_user limit, you can't buy any more gifts of this type. |
| 400 | [`TO_ID_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/to-id-invalid.md) | The specified `to_id` of the passed inputInvoiceStarGiftResale or inputInvoiceStarGiftTransfer is invalid. |
| 400 | [`USER_ID_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/user-id-invalid.md) | The provided user ID is invalid. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |
| 403 | [`BOT_ACCESS_FORBIDDEN`](https://edm115.github.io/miniproto/reference/telegram/errors/bot-access-forbidden.md) | The specified method *can* be used over a [business connection](https://core.telegram.org/api/bots/connected-business-bots) for some operations, but the specified query attempted an operation that is not allowed over a business connection. |
| 406 | [`API_GIFT_RESTRICTED_UPDATE_APP`](https://edm115.github.io/miniproto/reference/telegram/errors/api-gift-restricted-update-app.md) | Please update the app to access the gift API. |
| 406 | [`PRECHECKOUT_FAILED`](https://edm115.github.io/miniproto/reference/telegram/errors/precheckout-failed.md) | Precheckout failed, a detailed and localized description for the error will be emitted via an [updateServiceNotification as specified here &raquo;](https://core.telegram.org/api/errors#406-not-acceptable). |
| 406 | [`STARS_FORM_AMOUNT_MISMATCH`](https://edm115.github.io/miniproto/reference/telegram/errors/stars-form-amount-mismatch.md) | The form amount has changed, please fetch the new form using [payments.getPaymentForm](https://core.telegram.org/method/payments.getPaymentForm) and restart the process. |

## Accepted types

[`InputInvoice`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-invoice.md)
Known selected constructors: [`inputInvoiceBusinessBotTransferStars`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-invoice-business-bot-transfer-stars.md), [`inputInvoiceChatInviteSubscription`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-invoice-chat-invite-subscription.md), [`inputInvoiceMessage`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-invoice-message.md), [`inputInvoicePremiumAuthCode`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-invoice-premium-auth-code.md), [`inputInvoicePremiumGiftCode`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-invoice-premium-gift-code.md), [`inputInvoicePremiumGiftStars`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-invoice-premium-gift-stars.md), [`inputInvoiceSlug`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-invoice-slug.md), [`inputInvoiceStarGift`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-invoice-star-gift.md), [`inputInvoiceStarGiftAuctionBid`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-invoice-star-gift-auction-bid.md), [`inputInvoiceStarGiftDropOriginalDetails`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-invoice-star-gift-drop-original-details.md), [`inputInvoiceStarGiftPrepaidUpgrade`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-invoice-star-gift-prepaid-upgrade.md), [`inputInvoiceStarGiftResale`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-invoice-star-gift-resale.md), [`inputInvoiceStarGiftTransfer`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-invoice-star-gift-transfer.md), [`inputInvoiceStarGiftUpgrade`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-invoice-star-gift-upgrade.md), [`inputInvoiceStars`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-invoice-stars.md)

## Returned types

[`payments.PaymentResult`](https://edm115.github.io/miniproto/reference/telegram/types/results/payments-payment-result.md)
Known selected constructors: [`payments.paymentResult`](https://edm115.github.io/miniproto/reference/telegram/types/payments/payment-result.md), [`payments.paymentVerificationNeeded`](https://edm115.github.io/miniproto/reference/telegram/types/payments/payment-verification-needed.md)

## Related methods

[`payments.getPaymentForm()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/get-payment-form.md), [`payments.sendPaymentForm()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/send-payment-form.md), [`payments.validateRequestedInfo()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/validate-requested-info.md)

## Availability evidence

- business supported

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
