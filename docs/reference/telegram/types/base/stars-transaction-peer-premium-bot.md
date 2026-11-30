---
title: "starsTransactionPeerPremiumBot"
description: "No description provided by the pinned schema."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "starsTransactionPeerPremiumBot"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
schema_source: "tdlib"
constructor_id: "0x250dbaf8"
---

# `starsTransactionPeerPremiumBot`

No description provided by the pinned schema.

## Signature

```tl
starsTransactionPeerPremiumBot#250dbaf8 = StarsTransactionPeer;
```

## Result type

`StarsTransactionPeer`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| — | — | — | — | This declaration has no parameters. |

## Python binding

```python
from miniproto.raw.types import StarsTransactionPeerPremiumBot
```

Public access: `miniproto.raw.types.StarsTransactionPeerPremiumBot`.

## Class reference

```python
from miniproto.raw.types import StarsTransactionPeerPremiumBot

# Refer to the raw constructor class without constructing it or calling Telegram
constructor_type = StarsTransactionPeerPremiumBot
```

## Result family

[`StarsTransactionPeer`](/reference/telegram/types/results/stars-transaction-peer/)

## Relationships

- Result family: [`StarsTransactionPeer`](/reference/telegram/types/results/stars-transaction-peer/)
- Related constructors: [`starsTransactionPeer`](/reference/telegram/types/base/stars-transaction-peer/), [`starsTransactionPeerAPI`](/reference/telegram/types/base/stars-transaction-peer-api/), [`starsTransactionPeerAds`](/reference/telegram/types/base/stars-transaction-peer-ads/), [`starsTransactionPeerAppStore`](/reference/telegram/types/base/stars-transaction-peer-app-store/), [`starsTransactionPeerFragment`](/reference/telegram/types/base/stars-transaction-peer-fragment/), [`starsTransactionPeerPlayMarket`](/reference/telegram/types/base/stars-transaction-peer-play-market/), [`starsTransactionPeerUnsupported`](/reference/telegram/types/base/stars-transaction-peer-unsupported/)
- Accepted by: [`starsTransaction`](/reference/telegram/types/base/stars-transaction/)

## Provenance

- structural source: `tdlib`
- canonical schema: https://raw.githubusercontent.com/tdlib/td/refs/heads/master/td/generate/scheme/telegram_api.tl
- prose merge precedence: TDLib → Telegram Desktop → Core JSON
- source note: Canonical structure is the pinned TDLib telegram_api.tl; Layer 234 comes only from the matching Telegram Desktop end-of-file marker; core.telegram.org inputs enrich documentation and RPC error metadata without overriding structure.

## Source-diff notes

- tdlib_vs_core: changed_count=77; core_only_count=18; overlap_count=2338; tdlib_only_count=307
- tdlib_vs_tdesktop: changed_count=0; overlap_count=2634; tdesktop_only=null; tdlib_only=accessPointRule, bots.setBotSettings, help.configSimple, inputPeerPhotoFileLocationLegacy, inputStickerSetThumbLegacy, invokeWithApnsSecretPrefix, invokeWithBusinessConnectionPrefix, invokeWithGooglePlayIntegrityPrefix, invokeWithReCaptchaPrefix, ipPort, ipPortSecret
