---
title: "webDocument"
description: "Telegram type webDocument returning WebDocument."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "webDocument"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x1c570ed1"
---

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

[`WebDocument`](/reference/telegram/types/results/web-document/)

## Relationships

- Result family: [`WebDocument`](/reference/telegram/types/results/web-document/)
- Related constructors: [`webDocumentNoProxy`](/reference/telegram/types/base/web-document-no-proxy/)
- Accepted by: [`botInlineMessageMediaInvoice`](/reference/telegram/types/base/bot-inline-message-media-invoice/), [`botInlineResult`](/reference/telegram/types/base/bot-inline-result/), [`messageMediaInvoice`](/reference/telegram/types/base/message-media-invoice/), [`payments.paymentForm`](/reference/telegram/types/payments/payment-form/), [`payments.paymentFormStars`](/reference/telegram/types/payments/payment-form-stars/), [`payments.paymentReceipt`](/reference/telegram/types/payments/payment-receipt/), [`payments.paymentReceiptStars`](/reference/telegram/types/payments/payment-receipt-stars/), [`starsSubscription`](/reference/telegram/types/base/stars-subscription/), [`starsTransaction`](/reference/telegram/types/base/stars-transaction/), [`tonConnectManifest`](/reference/telegram/types/base/ton-connect-manifest/), [`wallet.nftItem`](/reference/telegram/types/wallet/nft-item/)

[Schema sources](/reference/telegram/#provenance)
