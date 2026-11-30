---
title: "payments.paymentFormStarGift"
description: "No description provided by the pinned schema."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "payments.paymentFormStarGift"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "payments"
schema_source: "tdlib"
constructor_id: "0xb425cfe1"
---

# `payments.paymentFormStarGift`

No description provided by the pinned schema.

## Signature

```tl
payments.paymentFormStarGift#b425cfe1 form_id:long invoice:Invoice = payments.PaymentForm;
```

## Result type

`payments.PaymentForm`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| form_id | long | — | — | No description provided by the pinned schema. |
| invoice | Invoice | — | — | No description provided by the pinned schema. |

## Python binding

```python
from miniproto.raw.types import PaymentsPaymentFormStarGift
```

Public access: `miniproto.raw.types.PaymentsPaymentFormStarGift`.

## Class reference

```python
from miniproto.raw.types import PaymentsPaymentFormStarGift

# Refer to the raw constructor class without constructing it or calling Telegram
constructor_type = PaymentsPaymentFormStarGift
```

## Result family

[`payments.PaymentForm`](/reference/telegram/types/results/payments-payment-form/)

## Relationships

- Result family: [`payments.PaymentForm`](/reference/telegram/types/results/payments-payment-form/)
- Related constructors: [`payments.paymentForm`](/reference/telegram/types/payments/payment-form/), [`payments.paymentFormStars`](/reference/telegram/types/payments/payment-form-stars/)
- Returned by: [`payments.getPaymentForm`](/reference/telegram/functions/payments/get-payment-form/)

## Provenance

- structural source: `tdlib`
- canonical schema: https://raw.githubusercontent.com/tdlib/td/refs/heads/master/td/generate/scheme/telegram_api.tl
- prose merge precedence: TDLib → Telegram Desktop → Core JSON
- source note: Canonical structure is the pinned TDLib telegram_api.tl; Layer 234 comes only from the matching Telegram Desktop end-of-file marker; core.telegram.org inputs enrich documentation and RPC error metadata without overriding structure.

## Source-diff notes

- tdlib_vs_core: changed_count=77; core_only_count=18; overlap_count=2338; tdlib_only_count=307
- tdlib_vs_tdesktop: changed_count=0; overlap_count=2634; tdesktop_only=null; tdlib_only=accessPointRule, bots.setBotSettings, help.configSimple, inputPeerPhotoFileLocationLegacy, inputStickerSetThumbLegacy, invokeWithApnsSecretPrefix, invokeWithBusinessConnectionPrefix, invokeWithGooglePlayIntegrityPrefix, invokeWithReCaptchaPrefix, ipPort, ipPortSecret
