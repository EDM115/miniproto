# payments.sendPaymentForm()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/payments/send-payment-form/

## Signature

```tl
payments.sendPaymentForm#2d03522f flags:# form_id:long invoice:InputInvoice requested_info_id:flags.0?string shipping_option_id:flags.1?string credentials:InputPaymentCredentials tip_amount:flags.2?long = payments.PaymentResult;
```

## Result type

`payments.PaymentResult`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| form_id | long | — | — |  |
| invoice | InputInvoice | — | — |  |
| requested_info_id | flags.0?string | flags.0 | — |  |
| shipping_option_id | flags.1?string | flags.1 | — |  |
| credentials | InputPaymentCredentials | — | — |  |
| tip_amount | flags.2?long | flags.2 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| requested_info_id | 0 | Controlled by `flags`; present when this bit is set. |
| shipping_option_id | 1 | Controlled by `flags`; present when this bit is set. |
| tip_amount | 2 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.functions import PaymentsSendPaymentForm
```

Public access: `miniproto.raw.functions.PaymentsSendPaymentForm`.

## Result family

[`payments.PaymentResult`](https://edm115.github.io/miniproto/reference/telegram/types/results/payments-payment-result.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`FORM_UNSUPPORTED`](https://edm115.github.io/miniproto/reference/telegram/errors/form-unsupported.md) | Please update your client. |
| 400 | [`INVOICE_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/invoice-invalid.md) | The specified invoice is invalid. |
| 400 | [`MESSAGE_ID_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/message-id-invalid.md) | The provided message id is invalid. |
| 400 | [`PAYMENT_CREDENTIALS_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/payment-credentials-invalid.md) | The specified payment credentials are invalid. |
| 400 | [`PEER_ID_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/peer-id-invalid.md) | The provided peer id is invalid. |
| 400 | [`TMP_PASSWORD_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/tmp-password-invalid.md) | The passed tmp_password is invalid. |

## Accepted types

[`InputInvoice`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-invoice.md), [`InputPaymentCredentials`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-payment-credentials.md)
Known selected constructors: [`inputInvoiceBusinessBotTransferStars`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-invoice-business-bot-transfer-stars.md), [`inputInvoiceChatInviteSubscription`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-invoice-chat-invite-subscription.md), [`inputInvoiceMessage`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-invoice-message.md), [`inputInvoicePremiumAuthCode`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-invoice-premium-auth-code.md), [`inputInvoicePremiumGiftCode`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-invoice-premium-gift-code.md), [`inputInvoicePremiumGiftStars`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-invoice-premium-gift-stars.md), [`inputInvoiceSlug`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-invoice-slug.md), [`inputInvoiceStarGift`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-invoice-star-gift.md), [`inputInvoiceStarGiftAuctionBid`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-invoice-star-gift-auction-bid.md), [`inputInvoiceStarGiftDropOriginalDetails`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-invoice-star-gift-drop-original-details.md), [`inputInvoiceStarGiftPrepaidUpgrade`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-invoice-star-gift-prepaid-upgrade.md), [`inputInvoiceStarGiftResale`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-invoice-star-gift-resale.md), [`inputInvoiceStarGiftTransfer`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-invoice-star-gift-transfer.md), [`inputInvoiceStarGiftUpgrade`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-invoice-star-gift-upgrade.md), [`inputInvoiceStars`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-invoice-stars.md), [`inputPaymentCredentials`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-payment-credentials.md), [`inputPaymentCredentialsApplePay`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-payment-credentials-apple-pay.md), [`inputPaymentCredentialsGooglePay`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-payment-credentials-google-pay.md), [`inputPaymentCredentialsSaved`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-payment-credentials-saved.md)

## Returned types

[`payments.PaymentResult`](https://edm115.github.io/miniproto/reference/telegram/types/results/payments-payment-result.md)
Known selected constructors: [`payments.paymentResult`](https://edm115.github.io/miniproto/reference/telegram/types/payments/payment-result.md), [`payments.paymentVerificationNeeded`](https://edm115.github.io/miniproto/reference/telegram/types/payments/payment-verification-needed.md)

## Related methods

[`payments.getPaymentForm()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/get-payment-form.md), [`payments.sendStarsForm()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/send-stars-form.md), [`payments.validateRequestedInfo()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/validate-requested-info.md)

## Availability evidence

- unauthenticated allowed
- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
