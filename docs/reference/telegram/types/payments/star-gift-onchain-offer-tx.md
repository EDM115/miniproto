---
title: "payments.starGiftOnchainOfferTx"
description: "No description provided by the pinned schema."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "payments.starGiftOnchainOfferTx"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "payments"
schema_source: "tdlib"
constructor_id: "0xfe5681cf"
---

# `payments.starGiftOnchainOfferTx`

No description provided by the pinned schema.

## Signature

```tl
payments.starGiftOnchainOfferTx#fe5681cf flags:# offer_id:long offer_address:string expires_at:int message:payments.StarGiftOnchainOfferTxMessage gasless_message:flags.3?payments.StarGiftOnchainOfferTxMessage rent_budget:flags.0?long execution_allowance:flags.0?long forward_amount:flags.1?long fine:flags.2?long = payments.StarGiftOnchainOfferTx;
```

## Result type

`payments.StarGiftOnchainOfferTx`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — | No description provided by the pinned schema. |
| offer_id | long | — | — | No description provided by the pinned schema. |
| offer_address | string | — | — | No description provided by the pinned schema. |
| expires_at | int | — | — | No description provided by the pinned schema. |
| message | payments.StarGiftOnchainOfferTxMessage | — | — | No description provided by the pinned schema. |
| gasless_message | flags.3?payments.StarGiftOnchainOfferTxMessage | flags.3 | — | No description provided by the pinned schema. |
| rent_budget | flags.0?long | flags.0 | — | No description provided by the pinned schema. |
| execution_allowance | flags.0?long | flags.0 | — | No description provided by the pinned schema. |
| forward_amount | flags.1?long | flags.1 | — | No description provided by the pinned schema. |
| fine | flags.2?long | flags.2 | — | No description provided by the pinned schema. |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| gasless_message | 3 | Controlled by `flags`; present when this bit is set. |
| rent_budget | 0 | Controlled by `flags`; present when this bit is set. |
| execution_allowance | 0 | Controlled by `flags`; present when this bit is set. |
| forward_amount | 1 | Controlled by `flags`; present when this bit is set. |
| fine | 2 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import PaymentsStarGiftOnchainOfferTx
```

Public access: `miniproto.raw.types.PaymentsStarGiftOnchainOfferTx`.

## Class reference

```python
from miniproto.raw.types import PaymentsStarGiftOnchainOfferTx

# Refer to the raw constructor class without constructing it or calling Telegram
constructor_type = PaymentsStarGiftOnchainOfferTx
```

## Result family

[`payments.StarGiftOnchainOfferTx`](/reference/telegram/types/results/payments-star-gift-onchain-offer-tx/)

## Relationships

- Result family: [`payments.StarGiftOnchainOfferTx`](/reference/telegram/types/results/payments-star-gift-onchain-offer-tx/)
- Returned by: [`payments.acceptStarGiftOnchainOffer`](/reference/telegram/functions/payments/accept-star-gift-onchain-offer/), [`payments.cancelStarGiftOnchainOffer`](/reference/telegram/functions/payments/cancel-star-gift-onchain-offer/), [`payments.sendStarGiftOnchainOffer`](/reference/telegram/functions/payments/send-star-gift-onchain-offer/)

## Provenance

- structural source: `tdlib`
- canonical schema: https://raw.githubusercontent.com/tdlib/td/refs/heads/master/td/generate/scheme/telegram_api.tl
- prose merge precedence: TDLib → Telegram Desktop → Core JSON
- source note: Canonical structure is the pinned TDLib telegram_api.tl; Layer 234 comes only from the matching Telegram Desktop end-of-file marker; core.telegram.org inputs enrich documentation and RPC error metadata without overriding structure.

## Source-diff notes

- tdlib_vs_core: changed_count=77; core_only_count=18; overlap_count=2338; tdlib_only_count=307
- tdlib_vs_tdesktop: changed_count=0; overlap_count=2634; tdesktop_only=null; tdlib_only=accessPointRule, bots.setBotSettings, help.configSimple, inputPeerPhotoFileLocationLegacy, inputStickerSetThumbLegacy, invokeWithApnsSecretPrefix, invokeWithBusinessConnectionPrefix, invokeWithGooglePlayIntegrityPrefix, invokeWithReCaptchaPrefix, ipPort, ipPortSecret
