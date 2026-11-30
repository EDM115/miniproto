---
title: "webDocumentNoProxy"
description: "Telegram type webDocumentNoProxy returning WebDocument."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "webDocumentNoProxy"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0xf9c8bcc6"
---

## Signature

```tl
webDocumentNoProxy#f9c8bcc6 url:string size:int mime_type:string attributes:Vector<DocumentAttribute> = WebDocument;
```

## Result type

`WebDocument`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| url | string | — | — |  |
| size | int | — | — |  |
| mime_type | string | — | — |  |
| attributes | Vector<DocumentAttribute> | — | — |  |

## Python binding

```python
from miniproto.raw.types import WebDocumentNoProxy
```

Public access: `miniproto.raw.types.WebDocumentNoProxy`.

## Result family

[`WebDocument`](/reference/telegram/types/results/web-document/)

## Relationships

- Result family: [`WebDocument`](/reference/telegram/types/results/web-document/)
- Related constructors: [`webDocument`](/reference/telegram/types/base/web-document/)
- Accepted by: [`botInlineMessageMediaInvoice`](/reference/telegram/types/base/bot-inline-message-media-invoice/), [`botInlineResult`](/reference/telegram/types/base/bot-inline-result/), [`messageMediaInvoice`](/reference/telegram/types/base/message-media-invoice/), [`payments.paymentForm`](/reference/telegram/types/payments/payment-form/), [`payments.paymentFormStars`](/reference/telegram/types/payments/payment-form-stars/), [`payments.paymentReceipt`](/reference/telegram/types/payments/payment-receipt/), [`payments.paymentReceiptStars`](/reference/telegram/types/payments/payment-receipt-stars/), [`starsSubscription`](/reference/telegram/types/base/stars-subscription/), [`starsTransaction`](/reference/telegram/types/base/stars-transaction/), [`tonConnectManifest`](/reference/telegram/types/base/ton-connect-manifest/), [`wallet.nftItem`](/reference/telegram/types/wallet/nft-item/)

[Schema sources](/reference/telegram/#provenance)
