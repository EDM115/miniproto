# payments.getPaymentForm()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/payments/get-payment-form/

## Signature

```tl
payments.getPaymentForm#37148dbb flags:# invoice:InputInvoice theme_params:flags.0?DataJSON = payments.PaymentForm;
```

## Result type

`payments.PaymentForm`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| invoice | InputInvoice | — | — |  |
| theme_params | flags.0?DataJSON | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| theme_params | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.functions import PaymentsGetPaymentForm
```

Public access: `miniproto.raw.functions.PaymentsGetPaymentForm`.

## Result family

[`payments.PaymentForm`](https://edm115.github.io/miniproto/reference/telegram/types/results/payments-payment-form.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BOOST_PEER_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/boost-peer-invalid.md) | The specified `boost_peer` is invalid. |
| 400 | [`BOT_INVOICE_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/bot-invoice-invalid.md) | The specified invoice is invalid. |
| 400 | [`BUSINESS_CONNECTION_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-invalid.md) | The `connection_id` passed to the wrapping [invokeWithBusinessConnection](https://core.telegram.org/api/business) call is invalid. |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`GIFT_MONTHS_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/gift-months-invalid.md) | The value passed in invoice.inputInvoicePremiumGiftStars.months is invalid. |
| 400 | [`GIFT_STARS_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/gift-stars-invalid.md) | The specified amount of stars is invalid. |
| 400 | [`INVOICE_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/invoice-invalid.md) | The specified invoice is invalid. |
| 400 | [`MESSAGE_ID_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/message-id-invalid.md) | The provided message id is invalid. |
| 400 | [`MESSAGE_TOO_LONG`](https://edm115.github.io/miniproto/reference/telegram/errors/message-too-long.md) | The provided message is too long. |
| 400 | [`MONTH_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/month-invalid.md) | The number of months specified in inputInvoicePremiumGiftStars.months is invalid. |
| 400 | [`MSG_ID_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/msg-id-invalid.md) | Invalid message ID provided. |
| 400 | [`NO_PAYMENT_NEEDED`](https://edm115.github.io/miniproto/reference/telegram/errors/no-payment-needed.md) | The upgrade/transfer of the specified gift was already paid for or is free. |
| 400 | [`PEER_ID_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/peer-id-invalid.md) | The provided peer id is invalid. |
| 400 | [`PREMIUM_PURPOSE_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/premium-purpose-invalid.md) | The specified InputStorePaymentPurpose is invalid. |
| 400 | [`SLUG_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/slug-invalid.md) | The specified invoice slug is invalid. |
| 400 | [`STARGIFT_ALREADY_CONVERTED`](https://edm115.github.io/miniproto/reference/telegram/errors/stargift-already-converted.md) | The specified star gift was already converted to Stars. |
| 400 | [`STARGIFT_ALREADY_REFUNDED`](https://edm115.github.io/miniproto/reference/telegram/errors/stargift-already-refunded.md) | The specified star gift was already refunded. |
| 400 | [`STARGIFT_ALREADY_UPGRADED`](https://edm115.github.io/miniproto/reference/telegram/errors/stargift-already-upgraded.md) | The specified gift was already upgraded to a collectible gift. |
| 400 | [`STARGIFT_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/stargift-invalid.md) | The passed gift is invalid. |
| 400 | [`STARGIFT_MESSAGE_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/stargift-message-invalid.md) | The specified inputInvoiceStarGift.message is invalid. |
| 400 | [`STARGIFT_NOT_FOUND`](https://edm115.github.io/miniproto/reference/telegram/errors/stargift-not-found.md) | The specified gift was not found. |
| 400 | [`STARGIFT_NOT_OWNER`](https://edm115.github.io/miniproto/reference/telegram/errors/stargift-not-owner.md) | You're not the owner of the gift you trying to transfer. |
| 400 | [`STARGIFT_NOT_UNIQUE`](https://edm115.github.io/miniproto/reference/telegram/errors/stargift-not-unique.md) | You can't transfer a non-collectible gift. |
| 400 | [`STARGIFT_OWNER_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/stargift-owner-invalid.md) | You cannot transfer or sell a gift owned by another user. |
| 400 | [`STARGIFT_PEER_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/stargift-peer-invalid.md) | The specified inputSavedStarGiftChat.peer is invalid. |
| 400 | [`STARGIFT_RESELL_CURRENCY_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/stargift-resell-currency-not-allowed.md) | You can't buy the gift using the specified currency (i.e. trying to pay in Stars for TON gifts). |
| 400 | [`STARGIFT_RESELL_TOO_EARLY_%d`](https://edm115.github.io/miniproto/reference/telegram/errors/stargift-resell-too-early.md) | You will be able to resell this gift in %d seconds. |
| 400 | [`STARGIFT_SLUG_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/stargift-slug-invalid.md) | The specified gift slug is invalid. |
| 400 | [`STARGIFT_TRANSFER_TOO_EARLY_%d`](https://edm115.github.io/miniproto/reference/telegram/errors/stargift-transfer-too-early.md) | You cannot transfer this gift yet, wait %d seconds. |
| 400 | [`STARGIFT_UPGRADE_UNAVAILABLE`](https://edm115.github.io/miniproto/reference/telegram/errors/stargift-upgrade-unavailable.md) | A received gift can only be upgraded to a collectible gift if the [messageActionStarGift](https://core.telegram.org/constructor/messageActionStarGift)/[savedStarGift](https://core.telegram.org/constructor/savedStarGift).`can_upgrade` flag is set. |
| 400 | [`TO_ID_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/to-id-invalid.md) | The specified `to_id` of the passed inputInvoiceStarGiftResale or inputInvoiceStarGiftTransfer is invalid. |
| 400 | [`UNTIL_DATE_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/until-date-invalid.md) | Invalid until date provided. |
| 403 | [`BOT_ACCESS_FORBIDDEN`](https://edm115.github.io/miniproto/reference/telegram/errors/bot-access-forbidden.md) | The specified method *can* be used over a [business connection](https://core.telegram.org/api/bots/connected-business-bots) for some operations, but the specified query attempted an operation that is not allowed over a business connection. |
| 403 | [`USER_DISALLOWED_STARGIFTS`](https://edm115.github.io/miniproto/reference/telegram/errors/user-disallowed-stargifts.md) | The recipient user has configured restrictions on which categories of star gifts they're willing to accept (unique, limited, or unlimited): the sender attempted to get a payment form for a gift that falls into a category the recipient has blocked. |
| 406 | [`API_GIFT_RESTRICTED_UPDATE_APP`](https://edm115.github.io/miniproto/reference/telegram/errors/api-gift-restricted-update-app.md) | Please update the app to access the gift API. |
| 406 | [`STARGIFT_EXPORT_IN_PROGRESS`](https://edm115.github.io/miniproto/reference/telegram/errors/stargift-export-in-progress.md) | A gift export is in progress, a detailed and localized description for the error will be emitted via an [updateServiceNotification as specified here &raquo;](https://core.telegram.org/api/errors#406-not-acceptable). |
| 406 | [`STARS_FORM_AMOUNT_MISMATCH`](https://edm115.github.io/miniproto/reference/telegram/errors/stars-form-amount-mismatch.md) | The form amount has changed, please fetch the new form using [payments.getPaymentForm](https://core.telegram.org/method/payments.getPaymentForm) and restart the process. |

## Accepted types

[`DataJSON`](https://edm115.github.io/miniproto/reference/telegram/types/results/data-json.md), [`InputInvoice`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-invoice.md)
Known selected constructors: [`dataJSON`](https://edm115.github.io/miniproto/reference/telegram/types/base/data-json.md), [`inputInvoiceBusinessBotTransferStars`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-invoice-business-bot-transfer-stars.md), [`inputInvoiceChatInviteSubscription`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-invoice-chat-invite-subscription.md), [`inputInvoiceMessage`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-invoice-message.md), [`inputInvoicePremiumAuthCode`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-invoice-premium-auth-code.md), [`inputInvoicePremiumGiftCode`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-invoice-premium-gift-code.md), [`inputInvoicePremiumGiftStars`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-invoice-premium-gift-stars.md), [`inputInvoiceSlug`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-invoice-slug.md), [`inputInvoiceStarGift`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-invoice-star-gift.md), [`inputInvoiceStarGiftAuctionBid`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-invoice-star-gift-auction-bid.md), [`inputInvoiceStarGiftDropOriginalDetails`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-invoice-star-gift-drop-original-details.md), [`inputInvoiceStarGiftPrepaidUpgrade`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-invoice-star-gift-prepaid-upgrade.md), [`inputInvoiceStarGiftResale`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-invoice-star-gift-resale.md), [`inputInvoiceStarGiftTransfer`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-invoice-star-gift-transfer.md), [`inputInvoiceStarGiftUpgrade`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-invoice-star-gift-upgrade.md), [`inputInvoiceStars`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-invoice-stars.md)

## Returned types

[`payments.PaymentForm`](https://edm115.github.io/miniproto/reference/telegram/types/results/payments-payment-form.md)
Known selected constructors: [`payments.paymentForm`](https://edm115.github.io/miniproto/reference/telegram/types/payments/payment-form.md), [`payments.paymentFormStarGift`](https://edm115.github.io/miniproto/reference/telegram/types/payments/payment-form-star-gift.md), [`payments.paymentFormStars`](https://edm115.github.io/miniproto/reference/telegram/types/payments/payment-form-stars.md)

## Related methods

[`bots.answerWebhookJSONQuery()`](https://edm115.github.io/miniproto/reference/telegram/functions/bots/answer-webhook-jsonquery.md), [`bots.invokeWebViewCustomMethod()`](https://edm115.github.io/miniproto/reference/telegram/functions/bots/invoke-web-view-custom-method.md), [`bots.sendCustomRequest()`](https://edm115.github.io/miniproto/reference/telegram/functions/bots/send-custom-request.md), [`help.acceptTermsOfService()`](https://edm115.github.io/miniproto/reference/telegram/functions/help/accept-terms-of-service.md), [`messages.requestAppWebView()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/request-app-web-view.md), [`messages.requestChatJoinWebView()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/request-chat-join-web-view.md), [`messages.requestMainWebView()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/request-main-web-view.md), [`messages.requestSimpleWebView()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/request-simple-web-view.md), [`messages.requestWebView()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/request-web-view.md), [`payments.assignPlayMarketTransaction()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/assign-play-market-transaction.md), [`payments.sendPaymentForm()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/send-payment-form.md), [`payments.sendStarsForm()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/send-stars-form.md), [`payments.validateRequestedInfo()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/validate-requested-info.md), [`phone.createConferenceCall()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/create-conference-call.md), [`phone.getCallConfig()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/get-call-config.md), [`phone.joinGroupCall()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/join-group-call.md), [`phone.joinGroupCallPresentation()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/join-group-call-presentation.md), [`phone.saveCallDebug()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/save-call-debug.md)

## Availability evidence

- business supported
- unauthenticated allowed

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
