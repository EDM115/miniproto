---
title: "payments.updateStarGiftOnchainPrice"
description: "No description provided by the pinned schema."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "payments.updateStarGiftOnchainPrice"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "payments"
schema_source: "tdlib"
constructor_id: "0xc240e3cf"
---

# `payments.updateStarGiftOnchainPrice`

No description provided by the pinned schema.

## Signature

```tl
payments.updateStarGiftOnchainPrice#c240e3cf slug:string amount:long = payments.StarGiftOnchainSalePayload;
```

## Result type

`payments.StarGiftOnchainSalePayload`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| slug | string | — | — | No description provided by the pinned schema. |
| amount | long | — | — | No description provided by the pinned schema. |

## Python binding

```python
from miniproto.raw.functions import PaymentsUpdateStarGiftOnchainPrice
```

Public access: `miniproto.raw.functions.PaymentsUpdateStarGiftOnchainPrice`.

## Class reference

```python
from miniproto.raw.functions import PaymentsUpdateStarGiftOnchainPrice

# Refer to the raw request class without constructing it or calling Telegram
request_type = PaymentsUpdateStarGiftOnchainPrice
```

## Result family

[`payments.StarGiftOnchainSalePayload`](/reference/telegram/types/results/payments-star-gift-onchain-sale-payload/)

## RPC errors

No RPC errors are mapped to this method by the pinned error database.

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`payments.StarGiftOnchainSalePayload`](/reference/telegram/types/results/payments-star-gift-onchain-sale-payload/)
Known selected constructors: [`payments.starGiftOnchainFixedSalePayload`](/reference/telegram/types/payments/star-gift-onchain-fixed-sale-payload/), [`payments.starGiftOnchainSalePayload`](/reference/telegram/types/payments/star-gift-onchain-sale-payload/)

## Related methods

[`payments.buyStarGiftOnchain`](/reference/telegram/functions/payments/buy-star-gift-onchain/), [`payments.cancelStarGiftOnchainSale`](/reference/telegram/functions/payments/cancel-star-gift-onchain-sale/)

## Provenance

- structural source: `tdlib`
- canonical schema: https://raw.githubusercontent.com/tdlib/td/refs/heads/master/td/generate/scheme/telegram_api.tl
- prose merge precedence: TDLib → Telegram Desktop → Core JSON
- source note: Canonical structure is the pinned TDLib telegram_api.tl; Layer 234 comes only from the matching Telegram Desktop end-of-file marker; core.telegram.org inputs enrich documentation and RPC error metadata without overriding structure.

## Source-diff notes

- tdlib_vs_core: changed_count=77; core_only_count=18; overlap_count=2338; tdlib_only_count=307
- tdlib_vs_tdesktop: changed_count=0; overlap_count=2634; tdesktop_only=null; tdlib_only=accessPointRule, bots.setBotSettings, help.configSimple, inputPeerPhotoFileLocationLegacy, inputStickerSetThumbLegacy, invokeWithApnsSecretPrefix, invokeWithBusinessConnectionPrefix, invokeWithGooglePlayIntegrityPrefix, invokeWithReCaptchaPrefix, ipPort, ipPortSecret
