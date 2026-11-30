---
title: "fragment.collectibleInfo"
description: "No description provided by the pinned schema."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "fragment.collectibleInfo"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "fragment"
schema_source: "tdlib"
constructor_id: "0x6ebdff91"
---

# `fragment.collectibleInfo`

No description provided by the pinned schema.

## Signature

```tl
fragment.collectibleInfo#6ebdff91 purchase_date:int currency:string amount:long crypto_currency:string crypto_amount:long url:string = fragment.CollectibleInfo;
```

## Result type

`fragment.CollectibleInfo`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| purchase_date | int | — | — | No description provided by the pinned schema. |
| currency | string | — | — | No description provided by the pinned schema. |
| amount | long | — | — | No description provided by the pinned schema. |
| crypto_currency | string | — | — | No description provided by the pinned schema. |
| crypto_amount | long | — | — | No description provided by the pinned schema. |
| url | string | — | — | No description provided by the pinned schema. |

## Python binding

```python
from miniproto.raw.types import FragmentCollectibleInfo
```

Public access: `miniproto.raw.types.FragmentCollectibleInfo`.

## Class reference

```python
from miniproto.raw.types import FragmentCollectibleInfo

# Refer to the raw constructor class without constructing it or calling Telegram
constructor_type = FragmentCollectibleInfo
```

## Result family

[`fragment.CollectibleInfo`](/reference/telegram/types/results/fragment-collectible-info/)

## Relationships

- Result family: [`fragment.CollectibleInfo`](/reference/telegram/types/results/fragment-collectible-info/)
- Returned by: [`fragment.getCollectibleInfo`](/reference/telegram/functions/fragment/get-collectible-info/)

## Provenance

- structural source: `tdlib`
- canonical schema: https://raw.githubusercontent.com/tdlib/td/refs/heads/master/td/generate/scheme/telegram_api.tl
- prose merge precedence: TDLib → Telegram Desktop → Core JSON
- source note: Canonical structure is the pinned TDLib telegram_api.tl; Layer 234 comes only from the matching Telegram Desktop end-of-file marker; core.telegram.org inputs enrich documentation and RPC error metadata without overriding structure.

## Source-diff notes

- tdlib_vs_core: changed_count=77; core_only_count=18; overlap_count=2338; tdlib_only_count=307
- tdlib_vs_tdesktop: changed_count=0; overlap_count=2634; tdesktop_only=null; tdlib_only=accessPointRule, bots.setBotSettings, help.configSimple, inputPeerPhotoFileLocationLegacy, inputStickerSetThumbLegacy, invokeWithApnsSecretPrefix, invokeWithBusinessConnectionPrefix, invokeWithGooglePlayIntegrityPrefix, invokeWithReCaptchaPrefix, ipPort, ipPortSecret
