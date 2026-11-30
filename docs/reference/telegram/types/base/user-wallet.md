---
title: "userWallet"
description: "No description provided by the pinned schema."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "userWallet"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
schema_source: "tdlib"
constructor_id: "0x454d2737"
---

# `userWallet`

No description provided by the pinned schema.

## Signature

```tl
userWallet#454d2737 flags:# address:string balance:long public_key:flags.0?bytes state_init:flags.0?bytes = UserWallet;
```

## Result type

`UserWallet`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — | No description provided by the pinned schema. |
| address | string | — | — | No description provided by the pinned schema. |
| balance | long | — | — | No description provided by the pinned schema. |
| public_key | flags.0?bytes | flags.0 | — | No description provided by the pinned schema. |
| state_init | flags.0?bytes | flags.0 | — | No description provided by the pinned schema. |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| public_key | 0 | Controlled by `flags`; present when this bit is set. |
| state_init | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import UserWallet
```

Public access: `miniproto.raw.types.UserWallet`.

## Class reference

```python
from miniproto.raw.types import UserWallet

# Refer to the raw constructor class without constructing it or calling Telegram
constructor_type = UserWallet
```

## Result family

[`UserWallet`](/reference/telegram/types/results/user-wallet/)

## Relationships

- Result family: [`UserWallet`](/reference/telegram/types/results/user-wallet/)
- Accepted by: [`widgetQueryTypeSentTransaction`](/reference/telegram/types/base/widget-query-type-sent-transaction/), [`widgetQueryTypeSignData`](/reference/telegram/types/base/widget-query-type-sign-data/)

## Provenance

- structural source: `tdlib`
- canonical schema: https://raw.githubusercontent.com/tdlib/td/refs/heads/master/td/generate/scheme/telegram_api.tl
- prose merge precedence: TDLib → Telegram Desktop → Core JSON
- source note: Canonical structure is the pinned TDLib telegram_api.tl; Layer 234 comes only from the matching Telegram Desktop end-of-file marker; core.telegram.org inputs enrich documentation and RPC error metadata without overriding structure.

## Source-diff notes

- tdlib_vs_core: changed_count=77; core_only_count=18; overlap_count=2338; tdlib_only_count=307
- tdlib_vs_tdesktop: changed_count=0; overlap_count=2634; tdesktop_only=null; tdlib_only=accessPointRule, bots.setBotSettings, help.configSimple, inputPeerPhotoFileLocationLegacy, inputStickerSetThumbLegacy, invokeWithApnsSecretPrefix, invokeWithBusinessConnectionPrefix, invokeWithGooglePlayIntegrityPrefix, invokeWithReCaptchaPrefix, ipPort, ipPortSecret
