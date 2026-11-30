---
title: "auctionBidLevel"
description: "No description provided by the pinned schema."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "auctionBidLevel"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
schema_source: "tdlib"
constructor_id: "0x310240cc"
---

# `auctionBidLevel`

No description provided by the pinned schema.

## Signature

```tl
auctionBidLevel#310240cc pos:int amount:long date:int = AuctionBidLevel;
```

## Result type

`AuctionBidLevel`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| pos | int | — | — | No description provided by the pinned schema. |
| amount | long | — | — | No description provided by the pinned schema. |
| date | int | — | — | No description provided by the pinned schema. |

## Python binding

```python
from miniproto.raw.types import AuctionBidLevel
```

Public access: `miniproto.raw.types.AuctionBidLevel`.

## Class reference

```python
from miniproto.raw.types import AuctionBidLevel

# Refer to the raw constructor class without constructing it or calling Telegram
constructor_type = AuctionBidLevel
```

## Result family

[`AuctionBidLevel`](/reference/telegram/types/results/auction-bid-level/)

## Relationships

- Result family: [`AuctionBidLevel`](/reference/telegram/types/results/auction-bid-level/)
- Accepted by: [`starGiftAuctionState`](/reference/telegram/types/base/star-gift-auction-state/)

## Provenance

- structural source: `tdlib`
- canonical schema: https://raw.githubusercontent.com/tdlib/td/refs/heads/master/td/generate/scheme/telegram_api.tl
- prose merge precedence: TDLib → Telegram Desktop → Core JSON
- source note: Canonical structure is the pinned TDLib telegram_api.tl; Layer 234 comes only from the matching Telegram Desktop end-of-file marker; core.telegram.org inputs enrich documentation and RPC error metadata without overriding structure.

## Source-diff notes

- tdlib_vs_core: changed_count=77; core_only_count=18; overlap_count=2338; tdlib_only_count=307
- tdlib_vs_tdesktop: changed_count=0; overlap_count=2634; tdesktop_only=null; tdlib_only=accessPointRule, bots.setBotSettings, help.configSimple, inputPeerPhotoFileLocationLegacy, inputStickerSetThumbLegacy, invokeWithApnsSecretPrefix, invokeWithBusinessConnectionPrefix, invokeWithGooglePlayIntegrityPrefix, invokeWithReCaptchaPrefix, ipPort, ipPortSecret
