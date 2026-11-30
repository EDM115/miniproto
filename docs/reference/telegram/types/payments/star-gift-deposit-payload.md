---
title: "payments.starGiftDepositPayload"
description: "No description provided by the pinned schema."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "payments.starGiftDepositPayload"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "payments"
schema_source: "tdlib"
constructor_id: "0x725bb4eb"
---

# `payments.starGiftDepositPayload`

No description provided by the pinned schema.

## Signature

```tl
payments.starGiftDepositPayload#725bb4eb nft_address:string payload:bytes amount:long = payments.StarGiftDepositPayload;
```

## Result type

`payments.StarGiftDepositPayload`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| nft_address | string | — | — | No description provided by the pinned schema. |
| payload | bytes | — | — | No description provided by the pinned schema. |
| amount | long | — | — | No description provided by the pinned schema. |

## Python binding

```python
from miniproto.raw.types import PaymentsStarGiftDepositPayload
```

Public access: `miniproto.raw.types.PaymentsStarGiftDepositPayload`.

## Class reference

```python
from miniproto.raw.types import PaymentsStarGiftDepositPayload

# Refer to the raw constructor class without constructing it or calling Telegram
constructor_type = PaymentsStarGiftDepositPayload
```

## Result family

[`payments.StarGiftDepositPayload`](/reference/telegram/types/results/payments-star-gift-deposit-payload/)

## Relationships

- Result family: [`payments.StarGiftDepositPayload`](/reference/telegram/types/results/payments-star-gift-deposit-payload/)
- Returned by: [`payments.depositStarGift`](/reference/telegram/functions/payments/deposit-star-gift/)

## Provenance

- structural source: `tdlib`
- canonical schema: https://raw.githubusercontent.com/tdlib/td/refs/heads/master/td/generate/scheme/telegram_api.tl
- prose merge precedence: TDLib → Telegram Desktop → Core JSON
- source note: Canonical structure is the pinned TDLib telegram_api.tl; Layer 234 comes only from the matching Telegram Desktop end-of-file marker; core.telegram.org inputs enrich documentation and RPC error metadata without overriding structure.

## Source-diff notes

- tdlib_vs_core: changed_count=77; core_only_count=18; overlap_count=2338; tdlib_only_count=307
- tdlib_vs_tdesktop: changed_count=0; overlap_count=2634; tdesktop_only=null; tdlib_only=accessPointRule, bots.setBotSettings, help.configSimple, inputPeerPhotoFileLocationLegacy, inputStickerSetThumbLegacy, invokeWithApnsSecretPrefix, invokeWithBusinessConnectionPrefix, invokeWithGooglePlayIntegrityPrefix, invokeWithReCaptchaPrefix, ipPort, ipPortSecret
