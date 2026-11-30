---
title: "payments.starGiftOnchainFixedSalePayload"
description: "No description provided by the pinned schema."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "payments.starGiftOnchainFixedSalePayload"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "payments"
schema_source: "tdlib"
constructor_id: "0x82f9c2b7"
---

# `payments.starGiftOnchainFixedSalePayload`

No description provided by the pinned schema.

## Signature

```tl
payments.starGiftOnchainFixedSalePayload#82f9c2b7 flags:# sale_address:string messages:Vector<payments.StarGiftOnchainOfferTxMessage> gasless_messages:flags.0?Vector<payments.StarGiftOnchainOfferTxMessage> = payments.StarGiftOnchainSalePayload;
```

## Result type

`payments.StarGiftOnchainSalePayload`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — | No description provided by the pinned schema. |
| sale_address | string | — | — | No description provided by the pinned schema. |
| messages | Vector<payments.StarGiftOnchainOfferTxMessage> | — | — | No description provided by the pinned schema. |
| gasless_messages | flags.0?Vector<payments.StarGiftOnchainOfferTxMessage> | flags.0 | — | No description provided by the pinned schema. |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| gasless_messages | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import PaymentsStarGiftOnchainFixedSalePayload
```

Public access: `miniproto.raw.types.PaymentsStarGiftOnchainFixedSalePayload`.

## Class reference

```python
from miniproto.raw.types import PaymentsStarGiftOnchainFixedSalePayload

# Refer to the raw constructor class without constructing it or calling Telegram
constructor_type = PaymentsStarGiftOnchainFixedSalePayload
```

## Result family

[`payments.StarGiftOnchainSalePayload`](/reference/telegram/types/results/payments-star-gift-onchain-sale-payload/)

## Relationships

- Result family: [`payments.StarGiftOnchainSalePayload`](/reference/telegram/types/results/payments-star-gift-onchain-sale-payload/)
- Related constructors: [`payments.starGiftOnchainSalePayload`](/reference/telegram/types/payments/star-gift-onchain-sale-payload/)
- Returned by: [`payments.buyStarGiftOnchain`](/reference/telegram/functions/payments/buy-star-gift-onchain/), [`payments.cancelStarGiftOnchainSale`](/reference/telegram/functions/payments/cancel-star-gift-onchain-sale/), [`payments.updateStarGiftOnchainPrice`](/reference/telegram/functions/payments/update-star-gift-onchain-price/)

## Provenance

- structural source: `tdlib`
- canonical schema: https://raw.githubusercontent.com/tdlib/td/refs/heads/master/td/generate/scheme/telegram_api.tl
- prose merge precedence: TDLib → Telegram Desktop → Core JSON
- source note: Canonical structure is the pinned TDLib telegram_api.tl; Layer 234 comes only from the matching Telegram Desktop end-of-file marker; core.telegram.org inputs enrich documentation and RPC error metadata without overriding structure.

## Source-diff notes

- tdlib_vs_core: changed_count=77; core_only_count=18; overlap_count=2338; tdlib_only_count=307
- tdlib_vs_tdesktop: changed_count=0; overlap_count=2634; tdesktop_only=null; tdlib_only=accessPointRule, bots.setBotSettings, help.configSimple, inputPeerPhotoFileLocationLegacy, inputStickerSetThumbLegacy, invokeWithApnsSecretPrefix, invokeWithBusinessConnectionPrefix, invokeWithGooglePlayIntegrityPrefix, invokeWithReCaptchaPrefix, ipPort, ipPortSecret
