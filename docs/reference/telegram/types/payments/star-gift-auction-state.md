---
title: "payments.starGiftAuctionState"
description: "No description provided by the pinned schema."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "payments.starGiftAuctionState"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "payments"
schema_source: "tdlib"
constructor_id: "0x6b39f4ec"
---

# `payments.starGiftAuctionState`

No description provided by the pinned schema.

## Signature

```tl
payments.starGiftAuctionState#6b39f4ec gift:StarGift state:StarGiftAuctionState user_state:StarGiftAuctionUserState timeout:int users:Vector<User> chats:Vector<Chat> = payments.StarGiftAuctionState;
```

## Result type

`payments.StarGiftAuctionState`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| gift | StarGift | — | — | No description provided by the pinned schema. |
| state | StarGiftAuctionState | — | — | No description provided by the pinned schema. |
| user_state | StarGiftAuctionUserState | — | — | No description provided by the pinned schema. |
| timeout | int | — | — | No description provided by the pinned schema. |
| users | Vector<User> | — | — | No description provided by the pinned schema. |
| chats | Vector<Chat> | — | — | No description provided by the pinned schema. |

## Python binding

```python
from miniproto.raw.types import PaymentsStarGiftAuctionState
```

Public access: `miniproto.raw.types.PaymentsStarGiftAuctionState`.

## Class reference

```python
from miniproto.raw.types import PaymentsStarGiftAuctionState

# Refer to the raw constructor class without constructing it or calling Telegram
constructor_type = PaymentsStarGiftAuctionState
```

## Result family

[`payments.StarGiftAuctionState`](/reference/telegram/types/results/payments-star-gift-auction-state/)

## Relationships

- Result family: [`payments.StarGiftAuctionState`](/reference/telegram/types/results/payments-star-gift-auction-state/)
- Returned by: [`payments.getStarGiftAuctionState`](/reference/telegram/functions/payments/get-star-gift-auction-state/)

## Provenance

- structural source: `tdlib`
- canonical schema: https://raw.githubusercontent.com/tdlib/td/refs/heads/master/td/generate/scheme/telegram_api.tl
- prose merge precedence: TDLib → Telegram Desktop → Core JSON
- source note: Canonical structure is the pinned TDLib telegram_api.tl; Layer 234 comes only from the matching Telegram Desktop end-of-file marker; core.telegram.org inputs enrich documentation and RPC error metadata without overriding structure.

## Source-diff notes

- tdlib_vs_core: changed_count=77; core_only_count=18; overlap_count=2338; tdlib_only_count=307
- tdlib_vs_tdesktop: changed_count=0; overlap_count=2634; tdesktop_only=null; tdlib_only=accessPointRule, bots.setBotSettings, help.configSimple, inputPeerPhotoFileLocationLegacy, inputStickerSetThumbLegacy, invokeWithApnsSecretPrefix, invokeWithBusinessConnectionPrefix, invokeWithGooglePlayIntegrityPrefix, invokeWithReCaptchaPrefix, ipPort, ipPortSecret
