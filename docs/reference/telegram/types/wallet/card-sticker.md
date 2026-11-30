---
title: "wallet.cardSticker"
description: "No description provided by the pinned schema."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "wallet.cardSticker"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "wallet"
schema_source: "tdlib"
constructor_id: "0xf3010cba"
---

# `wallet.cardSticker`

No description provided by the pinned schema.

## Signature

```tl
wallet.cardSticker#f3010cba coordinates:MediaAreaCoordinates nft:wallet.NftItem = wallet.CardSticker;
```

## Result type

`wallet.CardSticker`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| coordinates | MediaAreaCoordinates | — | — | No description provided by the pinned schema. |
| nft | wallet.NftItem | — | — | No description provided by the pinned schema. |

## Python binding

```python
from miniproto.raw.types import WalletCardSticker
```

Public access: `miniproto.raw.types.WalletCardSticker`.

## Class reference

```python
from miniproto.raw.types import WalletCardSticker

# Refer to the raw constructor class without constructing it or calling Telegram
constructor_type = WalletCardSticker
```

## Result family

[`wallet.CardSticker`](/reference/telegram/types/results/wallet-card-sticker/)

## Relationships

- Result family: [`wallet.CardSticker`](/reference/telegram/types/results/wallet-card-sticker/)
- Accepted by: [`wallet.card`](/reference/telegram/types/wallet/card/)

## Provenance

- structural source: `tdlib`
- canonical schema: https://raw.githubusercontent.com/tdlib/td/refs/heads/master/td/generate/scheme/telegram_api.tl
- prose merge precedence: TDLib → Telegram Desktop → Core JSON
- source note: Canonical structure is the pinned TDLib telegram_api.tl; Layer 234 comes only from the matching Telegram Desktop end-of-file marker; core.telegram.org inputs enrich documentation and RPC error metadata without overriding structure.

## Source-diff notes

- tdlib_vs_core: changed_count=77; core_only_count=18; overlap_count=2338; tdlib_only_count=307
- tdlib_vs_tdesktop: changed_count=0; overlap_count=2634; tdesktop_only=null; tdlib_only=accessPointRule, bots.setBotSettings, help.configSimple, inputPeerPhotoFileLocationLegacy, inputStickerSetThumbLegacy, invokeWithApnsSecretPrefix, invokeWithBusinessConnectionPrefix, invokeWithGooglePlayIntegrityPrefix, invokeWithReCaptchaPrefix, ipPort, ipPortSecret
