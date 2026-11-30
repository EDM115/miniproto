---
title: "walletUserAddress"
description: "No description provided by the pinned schema."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "walletUserAddress"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
schema_source: "tdlib"
constructor_id: "0xfe78eecc"
---

# `walletUserAddress`

No description provided by the pinned schema.

## Signature

```tl
walletUserAddress#fe78eecc flags:# user_id:flags.0?long address:string public_key:bytes = WalletUserAddress;
```

## Result type

`WalletUserAddress`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — | No description provided by the pinned schema. |
| user_id | flags.0?long | flags.0 | — | No description provided by the pinned schema. |
| address | string | — | — | No description provided by the pinned schema. |
| public_key | bytes | — | — | No description provided by the pinned schema. |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| user_id | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import WalletUserAddress
```

Public access: `miniproto.raw.types.WalletUserAddress`.

## Class reference

```python
from miniproto.raw.types import WalletUserAddress

# Refer to the raw constructor class without constructing it or calling Telegram
constructor_type = WalletUserAddress
```

## Result family

[`WalletUserAddress`](/reference/telegram/types/results/wallet-user-address/)

## Relationships

- Result family: [`WalletUserAddress`](/reference/telegram/types/results/wallet-user-address/)
- Accepted by: [`wallet.userAddresses`](/reference/telegram/types/wallet/user-addresses/)

## Provenance

- structural source: `tdlib`
- canonical schema: https://raw.githubusercontent.com/tdlib/td/refs/heads/master/td/generate/scheme/telegram_api.tl
- prose merge precedence: TDLib → Telegram Desktop → Core JSON
- source note: Canonical structure is the pinned TDLib telegram_api.tl; Layer 234 comes only from the matching Telegram Desktop end-of-file marker; core.telegram.org inputs enrich documentation and RPC error metadata without overriding structure.

## Source-diff notes

- tdlib_vs_core: changed_count=77; core_only_count=18; overlap_count=2338; tdlib_only_count=307
- tdlib_vs_tdesktop: changed_count=0; overlap_count=2634; tdesktop_only=null; tdlib_only=accessPointRule, bots.setBotSettings, help.configSimple, inputPeerPhotoFileLocationLegacy, inputStickerSetThumbLegacy, invokeWithApnsSecretPrefix, invokeWithBusinessConnectionPrefix, invokeWithGooglePlayIntegrityPrefix, invokeWithReCaptchaPrefix, ipPort, ipPortSecret
