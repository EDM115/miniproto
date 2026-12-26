---
title: "payments.sendPaymentForm"
description: "Telegram function payments.sendPaymentForm() returning payments.PaymentResult."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "payments.sendPaymentForm"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "payments"
layer: 238
schema_source: "tdlib"
constructor_id: "0x2d03522f"
---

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

[`payments.PaymentResult`](/reference/telegram/types/results/payments-payment-result/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`FORM_UNSUPPORTED`](/reference/telegram/errors/form-unsupported/) | Please update your client. |
| 400 | [`INVOICE_INVALID`](/reference/telegram/errors/invoice-invalid/) | The specified invoice is invalid. |
| 400 | [`MESSAGE_ID_INVALID`](/reference/telegram/errors/message-id-invalid/) | The provided message id is invalid. |
| 400 | [`PAYMENT_CREDENTIALS_INVALID`](/reference/telegram/errors/payment-credentials-invalid/) | The specified payment credentials are invalid. |
| 400 | [`PEER_ID_INVALID`](/reference/telegram/errors/peer-id-invalid/) | The provided peer id is invalid. |
| 400 | [`TMP_PASSWORD_INVALID`](/reference/telegram/errors/tmp-password-invalid/) | The passed tmp_password is invalid. |

## Accepted types

[`InputInvoice`](/reference/telegram/types/results/input-invoice/), [`InputPaymentCredentials`](/reference/telegram/types/results/input-payment-credentials/)
Known selected constructors: [`inputInvoiceBusinessBotTransferStars`](/reference/telegram/types/base/input-invoice-business-bot-transfer-stars/), [`inputInvoiceChatInviteSubscription`](/reference/telegram/types/base/input-invoice-chat-invite-subscription/), [`inputInvoiceMessage`](/reference/telegram/types/base/input-invoice-message/), [`inputInvoicePremiumAuthCode`](/reference/telegram/types/base/input-invoice-premium-auth-code/), [`inputInvoicePremiumGiftCode`](/reference/telegram/types/base/input-invoice-premium-gift-code/), [`inputInvoicePremiumGiftStars`](/reference/telegram/types/base/input-invoice-premium-gift-stars/), [`inputInvoiceSlug`](/reference/telegram/types/base/input-invoice-slug/), [`inputInvoiceStarGift`](/reference/telegram/types/base/input-invoice-star-gift/), [`inputInvoiceStarGiftAuctionBid`](/reference/telegram/types/base/input-invoice-star-gift-auction-bid/), [`inputInvoiceStarGiftDropOriginalDetails`](/reference/telegram/types/base/input-invoice-star-gift-drop-original-details/), [`inputInvoiceStarGiftPrepaidUpgrade`](/reference/telegram/types/base/input-invoice-star-gift-prepaid-upgrade/), [`inputInvoiceStarGiftResale`](/reference/telegram/types/base/input-invoice-star-gift-resale/), [`inputInvoiceStarGiftTransfer`](/reference/telegram/types/base/input-invoice-star-gift-transfer/), [`inputInvoiceStarGiftUpgrade`](/reference/telegram/types/base/input-invoice-star-gift-upgrade/), [`inputInvoiceStars`](/reference/telegram/types/base/input-invoice-stars/), [`inputPaymentCredentials`](/reference/telegram/types/base/input-payment-credentials/), [`inputPaymentCredentialsApplePay`](/reference/telegram/types/base/input-payment-credentials-apple-pay/), [`inputPaymentCredentialsGooglePay`](/reference/telegram/types/base/input-payment-credentials-google-pay/), [`inputPaymentCredentialsSaved`](/reference/telegram/types/base/input-payment-credentials-saved/)

## Returned types

[`payments.PaymentResult`](/reference/telegram/types/results/payments-payment-result/)
Known selected constructors: [`payments.paymentResult`](/reference/telegram/types/payments/payment-result/), [`payments.paymentVerificationNeeded`](/reference/telegram/types/payments/payment-verification-needed/)

## Related methods

[`payments.getPaymentForm()`](/reference/telegram/functions/payments/get-payment-form/), [`payments.sendStarsForm()`](/reference/telegram/functions/payments/send-stars-form/), [`payments.validateRequestedInfo()`](/reference/telegram/functions/payments/validate-requested-info/)

## Availability evidence

- unauthenticated allowed
- user only

[Schema sources](/reference/telegram/#provenance)
