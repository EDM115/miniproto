# payments.validateRequestedInfo()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/payments/validate-requested-info/

## Signature

```tl
payments.validateRequestedInfo#b6c8f12b flags:# save:flags.0?true invoice:InputInvoice info:PaymentRequestedInfo = payments.ValidatedRequestedInfo;
```

## Result type

`payments.ValidatedRequestedInfo`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| save | flags.0?true | flags.0 | — |  |
| invoice | InputInvoice | — | — |  |
| info | PaymentRequestedInfo | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| save | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.functions import PaymentsValidateRequestedInfo
```

Public access: `miniproto.raw.functions.PaymentsValidateRequestedInfo`.

## Result family

[`payments.ValidatedRequestedInfo`](https://edm115.github.io/miniproto/reference/telegram/types/results/payments-validated-requested-info.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`MESSAGE_ID_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/message-id-invalid.md) | The provided message id is invalid. |
| 400 | [`PEER_ID_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/peer-id-invalid.md) | The provided peer id is invalid. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

[`InputInvoice`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-invoice.md), [`PaymentRequestedInfo`](https://edm115.github.io/miniproto/reference/telegram/types/results/payment-requested-info.md)
Known selected constructors: [`inputInvoiceBusinessBotTransferStars`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-invoice-business-bot-transfer-stars.md), [`inputInvoiceChatInviteSubscription`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-invoice-chat-invite-subscription.md), [`inputInvoiceMessage`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-invoice-message.md), [`inputInvoicePremiumAuthCode`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-invoice-premium-auth-code.md), [`inputInvoicePremiumGiftCode`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-invoice-premium-gift-code.md), [`inputInvoicePremiumGiftStars`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-invoice-premium-gift-stars.md), [`inputInvoiceSlug`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-invoice-slug.md), [`inputInvoiceStarGift`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-invoice-star-gift.md), [`inputInvoiceStarGiftAuctionBid`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-invoice-star-gift-auction-bid.md), [`inputInvoiceStarGiftDropOriginalDetails`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-invoice-star-gift-drop-original-details.md), [`inputInvoiceStarGiftPrepaidUpgrade`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-invoice-star-gift-prepaid-upgrade.md), [`inputInvoiceStarGiftResale`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-invoice-star-gift-resale.md), [`inputInvoiceStarGiftTransfer`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-invoice-star-gift-transfer.md), [`inputInvoiceStarGiftUpgrade`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-invoice-star-gift-upgrade.md), [`inputInvoiceStars`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-invoice-stars.md), [`paymentRequestedInfo`](https://edm115.github.io/miniproto/reference/telegram/types/base/payment-requested-info.md)

## Returned types

[`payments.ValidatedRequestedInfo`](https://edm115.github.io/miniproto/reference/telegram/types/results/payments-validated-requested-info.md)
Known selected constructors: [`payments.validatedRequestedInfo`](https://edm115.github.io/miniproto/reference/telegram/types/payments/validated-requested-info.md)

## Related methods

[`payments.getPaymentForm()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/get-payment-form.md), [`payments.sendPaymentForm()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/send-payment-form.md), [`payments.sendStarsForm()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/send-stars-form.md)

## Availability evidence

- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
