---
title: "payments.starGiftOnchainOfferTxMessage"
description: "No description provided by the pinned schema."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "payments.starGiftOnchainOfferTxMessage"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "payments"
schema_source: "tdlib"
constructor_id: "0x889c8615"
---

# `payments.starGiftOnchainOfferTxMessage`

No description provided by the pinned schema.

## Signature

```tl
payments.starGiftOnchainOfferTxMessage#889c8615 flags:# destination:string value:long mode:int body:bytes init_state:flags.0?payments.StarGiftOnchainOfferTxInitState = payments.StarGiftOnchainOfferTxMessage;
```

## Result type

`payments.StarGiftOnchainOfferTxMessage`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — | No description provided by the pinned schema. |
| destination | string | — | — | No description provided by the pinned schema. |
| value | long | — | — | No description provided by the pinned schema. |
| mode | int | — | — | No description provided by the pinned schema. |
| body | bytes | — | — | No description provided by the pinned schema. |
| init_state | flags.0?payments.StarGiftOnchainOfferTxInitState | flags.0 | — | No description provided by the pinned schema. |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| init_state | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import PaymentsStarGiftOnchainOfferTxMessage
```

Public access: `miniproto.raw.types.PaymentsStarGiftOnchainOfferTxMessage`.

## Class reference

```python
from miniproto.raw.types import PaymentsStarGiftOnchainOfferTxMessage

# Refer to the raw constructor class without constructing it or calling Telegram
constructor_type = PaymentsStarGiftOnchainOfferTxMessage
```

## Result family

[`payments.StarGiftOnchainOfferTxMessage`](/reference/telegram/types/results/payments-star-gift-onchain-offer-tx-message/)

## Relationships

- Result family: [`payments.StarGiftOnchainOfferTxMessage`](/reference/telegram/types/results/payments-star-gift-onchain-offer-tx-message/)
- Accepted by: [`payments.starGiftOnchainFixedSalePayload`](/reference/telegram/types/payments/star-gift-onchain-fixed-sale-payload/), [`payments.starGiftOnchainOfferTx`](/reference/telegram/types/payments/star-gift-onchain-offer-tx/)

## Provenance

- structural source: `tdlib`
- canonical schema: https://raw.githubusercontent.com/tdlib/td/refs/heads/master/td/generate/scheme/telegram_api.tl
- prose merge precedence: TDLib → Telegram Desktop → Core JSON
- source note: Canonical structure is the pinned TDLib telegram_api.tl; Layer 234 comes only from the matching Telegram Desktop end-of-file marker; core.telegram.org inputs enrich documentation and RPC error metadata without overriding structure.

## Source-diff notes

- tdlib_vs_core: changed_count=77; core_only_count=18; overlap_count=2338; tdlib_only_count=307
- tdlib_vs_tdesktop: changed_count=0; overlap_count=2634; tdesktop_only=null; tdlib_only=accessPointRule, bots.setBotSettings, help.configSimple, inputPeerPhotoFileLocationLegacy, inputStickerSetThumbLegacy, invokeWithApnsSecretPrefix, invokeWithBusinessConnectionPrefix, invokeWithGooglePlayIntegrityPrefix, invokeWithReCaptchaPrefix, ipPort, ipPortSecret
