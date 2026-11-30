---
title: "premiumGiftCodeOption"
description: "No description provided by the pinned schema."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "premiumGiftCodeOption"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
schema_source: "tdlib"
constructor_id: "0x257e962b"
---

# `premiumGiftCodeOption`

No description provided by the pinned schema.

## Signature

```tl
premiumGiftCodeOption#257e962b flags:# users:int months:int store_product:flags.0?string store_quantity:flags.1?int currency:string amount:long = PremiumGiftCodeOption;
```

## Result type

`PremiumGiftCodeOption`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — | No description provided by the pinned schema. |
| users | int | — | — | No description provided by the pinned schema. |
| months | int | — | — | No description provided by the pinned schema. |
| store_product | flags.0?string | flags.0 | — | No description provided by the pinned schema. |
| store_quantity | flags.1?int | flags.1 | — | No description provided by the pinned schema. |
| currency | string | — | — | No description provided by the pinned schema. |
| amount | long | — | — | No description provided by the pinned schema. |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| store_product | 0 | Controlled by `flags`; present when this bit is set. |
| store_quantity | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import PremiumGiftCodeOption
```

Public access: `miniproto.raw.types.PremiumGiftCodeOption`.

## Class reference

```python
from miniproto.raw.types import PremiumGiftCodeOption

# Refer to the raw constructor class without constructing it or calling Telegram
constructor_type = PremiumGiftCodeOption
```

## Result family

[`PremiumGiftCodeOption`](/reference/telegram/types/results/premium-gift-code-option/)

## Relationships

- Result family: [`PremiumGiftCodeOption`](/reference/telegram/types/results/premium-gift-code-option/)
- Accepted by: [`inputInvoicePremiumGiftCode`](/reference/telegram/types/base/input-invoice-premium-gift-code/)
- Returned by: [`payments.getPremiumGiftCodeOptions`](/reference/telegram/functions/payments/get-premium-gift-code-options/)

## Provenance

- structural source: `tdlib`
- canonical schema: https://raw.githubusercontent.com/tdlib/td/refs/heads/master/td/generate/scheme/telegram_api.tl
- prose merge precedence: TDLib → Telegram Desktop → Core JSON
- source note: Canonical structure is the pinned TDLib telegram_api.tl; Layer 234 comes only from the matching Telegram Desktop end-of-file marker; core.telegram.org inputs enrich documentation and RPC error metadata without overriding structure.

## Source-diff notes

- tdlib_vs_core: changed_count=77; core_only_count=18; overlap_count=2338; tdlib_only_count=307
- tdlib_vs_tdesktop: changed_count=0; overlap_count=2634; tdesktop_only=null; tdlib_only=accessPointRule, bots.setBotSettings, help.configSimple, inputPeerPhotoFileLocationLegacy, inputStickerSetThumbLegacy, invokeWithApnsSecretPrefix, invokeWithBusinessConnectionPrefix, invokeWithGooglePlayIntegrityPrefix, invokeWithReCaptchaPrefix, ipPort, ipPortSecret
