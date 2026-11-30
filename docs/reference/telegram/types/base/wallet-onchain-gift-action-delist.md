---
title: "walletOnchainGiftActionDelist"
description: "No description provided by the pinned schema."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "walletOnchainGiftActionDelist"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
schema_source: "tdlib"
constructor_id: "0x9a082f8e"
---

# `walletOnchainGiftActionDelist`

No description provided by the pinned schema.

## Signature

```tl
walletOnchainGiftActionDelist#9a082f8e = WalletOnchainGiftAction;
```

## Result type

`WalletOnchainGiftAction`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| — | — | — | — | This declaration has no parameters. |

## Python binding

```python
from miniproto.raw.types import WalletOnchainGiftActionDelist
```

Public access: `miniproto.raw.types.WalletOnchainGiftActionDelist`.

## Class reference

```python
from miniproto.raw.types import WalletOnchainGiftActionDelist

# Refer to the raw constructor class without constructing it or calling Telegram
constructor_type = WalletOnchainGiftActionDelist
```

## Result family

[`WalletOnchainGiftAction`](/reference/telegram/types/results/wallet-onchain-gift-action/)

## Relationships

- Result family: [`WalletOnchainGiftAction`](/reference/telegram/types/results/wallet-onchain-gift-action/)
- Related constructors: [`walletOnchainGiftActionBuy`](/reference/telegram/types/base/wallet-onchain-gift-action-buy/), [`walletOnchainGiftActionChangePrice`](/reference/telegram/types/base/wallet-onchain-gift-action-change-price/), [`walletOnchainGiftActionOfferAccept`](/reference/telegram/types/base/wallet-onchain-gift-action-offer-accept/), [`walletOnchainGiftActionOfferCancel`](/reference/telegram/types/base/wallet-onchain-gift-action-offer-cancel/), [`walletOnchainGiftActionOfferCreate`](/reference/telegram/types/base/wallet-onchain-gift-action-offer-create/), [`walletOnchainGiftActionOfferDecline`](/reference/telegram/types/base/wallet-onchain-gift-action-offer-decline/), [`walletOnchainGiftActionOfferExpire`](/reference/telegram/types/base/wallet-onchain-gift-action-offer-expire/)
- Accepted by: [`walletTransactionPeerOnchainGift`](/reference/telegram/types/base/wallet-transaction-peer-onchain-gift/)

## Provenance

- structural source: `tdlib`
- canonical schema: https://raw.githubusercontent.com/tdlib/td/refs/heads/master/td/generate/scheme/telegram_api.tl
- prose merge precedence: TDLib → Telegram Desktop → Core JSON
- source note: Canonical structure is the pinned TDLib telegram_api.tl; Layer 234 comes only from the matching Telegram Desktop end-of-file marker; core.telegram.org inputs enrich documentation and RPC error metadata without overriding structure.

## Source-diff notes

- tdlib_vs_core: changed_count=77; core_only_count=18; overlap_count=2338; tdlib_only_count=307
- tdlib_vs_tdesktop: changed_count=0; overlap_count=2634; tdesktop_only=null; tdlib_only=accessPointRule, bots.setBotSettings, help.configSimple, inputPeerPhotoFileLocationLegacy, inputStickerSetThumbLegacy, invokeWithApnsSecretPrefix, invokeWithBusinessConnectionPrefix, invokeWithGooglePlayIntegrityPrefix, invokeWithReCaptchaPrefix, ipPort, ipPortSecret
