---
title: "payments.cancelStarGiftOnchainOffer"
description: "No description provided by the pinned schema."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "payments.cancelStarGiftOnchainOffer"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "payments"
schema_source: "tdlib"
constructor_id: "0x1c12babc"
---

# `payments.cancelStarGiftOnchainOffer`

No description provided by the pinned schema.

## Signature

```tl
payments.cancelStarGiftOnchainOffer#1c12babc offer_msg_id:int = payments.StarGiftOnchainOfferTx;
```

## Result type

`payments.StarGiftOnchainOfferTx`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| offer_msg_id | int | — | — | No description provided by the pinned schema. |

## Python binding

```python
from miniproto.raw.functions import PaymentsCancelStarGiftOnchainOffer
```

Public access: `miniproto.raw.functions.PaymentsCancelStarGiftOnchainOffer`.

## Class reference

```python
from miniproto.raw.functions import PaymentsCancelStarGiftOnchainOffer

# Refer to the raw request class without constructing it or calling Telegram
request_type = PaymentsCancelStarGiftOnchainOffer
```

## Result family

[`payments.StarGiftOnchainOfferTx`](/reference/telegram/types/results/payments-star-gift-onchain-offer-tx/)

## RPC errors

No RPC errors are mapped to this method by the pinned error database.

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`payments.StarGiftOnchainOfferTx`](/reference/telegram/types/results/payments-star-gift-onchain-offer-tx/)
Known selected constructors: [`payments.starGiftOnchainOfferTx`](/reference/telegram/types/payments/star-gift-onchain-offer-tx/)

## Related methods

[`payments.acceptStarGiftOnchainOffer`](/reference/telegram/functions/payments/accept-star-gift-onchain-offer/), [`payments.sendStarGiftOnchainOffer`](/reference/telegram/functions/payments/send-star-gift-onchain-offer/)

## Provenance

- structural source: `tdlib`
- canonical schema: https://raw.githubusercontent.com/tdlib/td/refs/heads/master/td/generate/scheme/telegram_api.tl
- prose merge precedence: TDLib → Telegram Desktop → Core JSON
- source note: Canonical structure is the pinned TDLib telegram_api.tl; Layer 234 comes only from the matching Telegram Desktop end-of-file marker; core.telegram.org inputs enrich documentation and RPC error metadata without overriding structure.

## Source-diff notes

- tdlib_vs_core: changed_count=77; core_only_count=18; overlap_count=2338; tdlib_only_count=307
- tdlib_vs_tdesktop: changed_count=0; overlap_count=2634; tdesktop_only=null; tdlib_only=accessPointRule, bots.setBotSettings, help.configSimple, inputPeerPhotoFileLocationLegacy, inputStickerSetThumbLegacy, invokeWithApnsSecretPrefix, invokeWithBusinessConnectionPrefix, invokeWithGooglePlayIntegrityPrefix, invokeWithReCaptchaPrefix, ipPort, ipPortSecret
