---
title: "payments.starsRevenueAdsAccountUrl"
description: "No description provided by the pinned schema."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "payments.starsRevenueAdsAccountUrl"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "payments"
schema_source: "tdlib"
constructor_id: "0x394e7f21"
---

# `payments.starsRevenueAdsAccountUrl`

No description provided by the pinned schema.

## Signature

```tl
payments.starsRevenueAdsAccountUrl#394e7f21 url:string = payments.StarsRevenueAdsAccountUrl;
```

## Result type

`payments.StarsRevenueAdsAccountUrl`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| url | string | — | — | No description provided by the pinned schema. |

## Python binding

```python
from miniproto.raw.types import PaymentsStarsRevenueAdsAccountUrl
```

Public access: `miniproto.raw.types.PaymentsStarsRevenueAdsAccountUrl`.

## Class reference

```python
from miniproto.raw.types import PaymentsStarsRevenueAdsAccountUrl

# Refer to the raw constructor class without constructing it or calling Telegram
constructor_type = PaymentsStarsRevenueAdsAccountUrl
```

## Result family

[`payments.StarsRevenueAdsAccountUrl`](/reference/telegram/types/results/payments-stars-revenue-ads-account-url/)

## Relationships

- Result family: [`payments.StarsRevenueAdsAccountUrl`](/reference/telegram/types/results/payments-stars-revenue-ads-account-url/)
- Returned by: [`payments.getStarsRevenueAdsAccountUrl`](/reference/telegram/functions/payments/get-stars-revenue-ads-account-url/)

## Provenance

- structural source: `tdlib`
- canonical schema: https://raw.githubusercontent.com/tdlib/td/refs/heads/master/td/generate/scheme/telegram_api.tl
- prose merge precedence: TDLib → Telegram Desktop → Core JSON
- source note: Canonical structure is the pinned TDLib telegram_api.tl; Layer 234 comes only from the matching Telegram Desktop end-of-file marker; core.telegram.org inputs enrich documentation and RPC error metadata without overriding structure.

## Source-diff notes

- tdlib_vs_core: changed_count=77; core_only_count=18; overlap_count=2338; tdlib_only_count=307
- tdlib_vs_tdesktop: changed_count=0; overlap_count=2634; tdesktop_only=null; tdlib_only=accessPointRule, bots.setBotSettings, help.configSimple, inputPeerPhotoFileLocationLegacy, inputStickerSetThumbLegacy, invokeWithApnsSecretPrefix, invokeWithBusinessConnectionPrefix, invokeWithGooglePlayIntegrityPrefix, invokeWithReCaptchaPrefix, ipPort, ipPortSecret
