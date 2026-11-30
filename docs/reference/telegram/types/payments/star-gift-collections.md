---
title: "payments.starGiftCollections"
description: "No description provided by the pinned schema."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "payments.starGiftCollections"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "payments"
schema_source: "tdlib"
constructor_id: "0x8a2932f3"
---

# `payments.starGiftCollections`

No description provided by the pinned schema.

## Signature

```tl
payments.starGiftCollections#8a2932f3 collections:Vector<StarGiftCollection> = payments.StarGiftCollections;
```

## Result type

`payments.StarGiftCollections`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| collections | Vector<StarGiftCollection> | — | — | No description provided by the pinned schema. |

## Python binding

```python
from miniproto.raw.types import PaymentsStarGiftCollections
```

Public access: `miniproto.raw.types.PaymentsStarGiftCollections`.

## Class reference

```python
from miniproto.raw.types import PaymentsStarGiftCollections

# Refer to the raw constructor class without constructing it or calling Telegram
constructor_type = PaymentsStarGiftCollections
```

## Result family

[`payments.StarGiftCollections`](/reference/telegram/types/results/payments-star-gift-collections/)

## Relationships

- Result family: [`payments.StarGiftCollections`](/reference/telegram/types/results/payments-star-gift-collections/)
- Related constructors: [`payments.starGiftCollectionsNotModified`](/reference/telegram/types/payments/star-gift-collections-not-modified/)
- Returned by: [`payments.getStarGiftCollections`](/reference/telegram/functions/payments/get-star-gift-collections/)

## Provenance

- structural source: `tdlib`
- canonical schema: https://raw.githubusercontent.com/tdlib/td/refs/heads/master/td/generate/scheme/telegram_api.tl
- prose merge precedence: TDLib → Telegram Desktop → Core JSON
- source note: Canonical structure is the pinned TDLib telegram_api.tl; Layer 234 comes only from the matching Telegram Desktop end-of-file marker; core.telegram.org inputs enrich documentation and RPC error metadata without overriding structure.

## Source-diff notes

- tdlib_vs_core: changed_count=77; core_only_count=18; overlap_count=2338; tdlib_only_count=307
- tdlib_vs_tdesktop: changed_count=0; overlap_count=2634; tdesktop_only=null; tdlib_only=accessPointRule, bots.setBotSettings, help.configSimple, inputPeerPhotoFileLocationLegacy, inputStickerSetThumbLegacy, invokeWithApnsSecretPrefix, invokeWithBusinessConnectionPrefix, invokeWithGooglePlayIntegrityPrefix, invokeWithReCaptchaPrefix, ipPort, ipPortSecret
