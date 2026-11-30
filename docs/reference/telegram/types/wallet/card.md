---
title: "wallet.card"
description: "No description provided by the pinned schema."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "wallet.card"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "wallet"
schema_source: "tdlib"
constructor_id: "0x8ed043b1"
---

# `wallet.card`

No description provided by the pinned schema.

## Signature

```tl
wallet.card#8ed043b1 flags:# stickers:flags.0?Vector<wallet.CardSticker> bg_nft_item:flags.1?wallet.NftItem address:string balance:long = wallet.Card;
```

## Result type

`wallet.Card`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — | No description provided by the pinned schema. |
| stickers | flags.0?Vector<wallet.CardSticker> | flags.0 | — | No description provided by the pinned schema. |
| bg_nft_item | flags.1?wallet.NftItem | flags.1 | — | No description provided by the pinned schema. |
| address | string | — | — | No description provided by the pinned schema. |
| balance | long | — | — | No description provided by the pinned schema. |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| stickers | 0 | Controlled by `flags`; present when this bit is set. |
| bg_nft_item | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import WalletCard
```

Public access: `miniproto.raw.types.WalletCard`.

## Class reference

```python
from miniproto.raw.types import WalletCard

# Refer to the raw constructor class without constructing it or calling Telegram
constructor_type = WalletCard
```

## Result family

[`wallet.Card`](/reference/telegram/types/results/wallet-card/)

## Relationships

- Result family: [`wallet.Card`](/reference/telegram/types/results/wallet-card/)
- Accepted by: [`updateBotWidgetCopyQuery`](/reference/telegram/types/base/update-bot-widget-copy-query/), [`updateBotWidgetQuery`](/reference/telegram/types/base/update-bot-widget-query/), [`updateInlineBotWidgetQuery`](/reference/telegram/types/base/update-inline-bot-widget-query/), [`userFull`](/reference/telegram/types/base/user-full/)
- Returned by: [`wallet.setCardStickers`](/reference/telegram/functions/wallet/set-card-stickers/)

## Provenance

- structural source: `tdlib`
- canonical schema: https://raw.githubusercontent.com/tdlib/td/refs/heads/master/td/generate/scheme/telegram_api.tl
- prose merge precedence: TDLib → Telegram Desktop → Core JSON
- source note: Canonical structure is the pinned TDLib telegram_api.tl; Layer 234 comes only from the matching Telegram Desktop end-of-file marker; core.telegram.org inputs enrich documentation and RPC error metadata without overriding structure.

## Source-diff notes

- tdlib_vs_core: changed_count=77; core_only_count=18; overlap_count=2338; tdlib_only_count=307
- tdlib_vs_tdesktop: changed_count=0; overlap_count=2634; tdesktop_only=null; tdlib_only=accessPointRule, bots.setBotSettings, help.configSimple, inputPeerPhotoFileLocationLegacy, inputStickerSetThumbLegacy, invokeWithApnsSecretPrefix, invokeWithBusinessConnectionPrefix, invokeWithGooglePlayIntegrityPrefix, invokeWithReCaptchaPrefix, ipPort, ipPortSecret
