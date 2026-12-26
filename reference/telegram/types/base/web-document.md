# webDocument

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/web-document/

## Signature

```tl
webDocument#1c570ed1 url:string access_hash:long size:int mime_type:string attributes:Vector<DocumentAttribute> = WebDocument;
```

## Result type

`WebDocument`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| url | string | — | — |  |
| access_hash | long | — | — |  |
| size | int | — | — |  |
| mime_type | string | — | — |  |
| attributes | Vector<DocumentAttribute> | — | — |  |

## Python binding

```python
from miniproto.raw.types import WebDocument
```

Public access: `miniproto.raw.types.WebDocument`.

## Result family

[`WebDocument`](https://edm115.github.io/miniproto/reference/telegram/types/results/web-document.md)

## Relationships

- Result family: [`WebDocument`](https://edm115.github.io/miniproto/reference/telegram/types/results/web-document.md)
- Related constructors: [`webDocumentNoProxy`](https://edm115.github.io/miniproto/reference/telegram/types/base/web-document-no-proxy.md)
- Accepted by: [`botInlineMessageMediaInvoice`](https://edm115.github.io/miniproto/reference/telegram/types/base/bot-inline-message-media-invoice.md), [`botInlineResult`](https://edm115.github.io/miniproto/reference/telegram/types/base/bot-inline-result.md), [`messageMediaInvoice`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-media-invoice.md), [`payments.paymentForm`](https://edm115.github.io/miniproto/reference/telegram/types/payments/payment-form.md), [`payments.paymentFormStars`](https://edm115.github.io/miniproto/reference/telegram/types/payments/payment-form-stars.md), [`payments.paymentReceipt`](https://edm115.github.io/miniproto/reference/telegram/types/payments/payment-receipt.md), [`payments.paymentReceiptStars`](https://edm115.github.io/miniproto/reference/telegram/types/payments/payment-receipt-stars.md), [`starsSubscription`](https://edm115.github.io/miniproto/reference/telegram/types/base/stars-subscription.md), [`starsTransaction`](https://edm115.github.io/miniproto/reference/telegram/types/base/stars-transaction.md), [`tonConnectManifest`](https://edm115.github.io/miniproto/reference/telegram/types/base/ton-connect-manifest.md), [`wallet.nftItem`](https://edm115.github.io/miniproto/reference/telegram/types/wallet/nft-item.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
