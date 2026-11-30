---
title: "starsTopupOption"
description: "No description provided by the pinned schema."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "starsTopupOption"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
schema_source: "tdlib"
constructor_id: "0x0bd915c0"
---

# `starsTopupOption`

No description provided by the pinned schema.

## Signature

```tl
starsTopupOption#0bd915c0 flags:# extended:flags.1?true stars:long store_product:flags.0?string currency:string amount:long = StarsTopupOption;
```

## Result type

`StarsTopupOption`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — | No description provided by the pinned schema. |
| extended | flags.1?true | flags.1 | — | No description provided by the pinned schema. |
| stars | long | — | — | No description provided by the pinned schema. |
| store_product | flags.0?string | flags.0 | — | No description provided by the pinned schema. |
| currency | string | — | — | No description provided by the pinned schema. |
| amount | long | — | — | No description provided by the pinned schema. |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| extended | 1 | Controlled by `flags`; present when this bit is set. |
| store_product | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import StarsTopupOption
```

Public access: `miniproto.raw.types.StarsTopupOption`.

## Class reference

```python
from miniproto.raw.types import StarsTopupOption

# Refer to the raw constructor class without constructing it or calling Telegram
constructor_type = StarsTopupOption
```

## Result family

[`StarsTopupOption`](/reference/telegram/types/results/stars-topup-option/)

## Relationships

- Result family: [`StarsTopupOption`](/reference/telegram/types/results/stars-topup-option/)
- Returned by: [`payments.getStarsTopupOptions`](/reference/telegram/functions/payments/get-stars-topup-options/)

## Provenance

- structural source: `tdlib`
- canonical schema: https://raw.githubusercontent.com/tdlib/td/refs/heads/master/td/generate/scheme/telegram_api.tl
- prose merge precedence: TDLib → Telegram Desktop → Core JSON
- source note: Canonical structure is the pinned TDLib telegram_api.tl; Layer 234 comes only from the matching Telegram Desktop end-of-file marker; core.telegram.org inputs enrich documentation and RPC error metadata without overriding structure.

## Source-diff notes

- tdlib_vs_core: changed_count=77; core_only_count=18; overlap_count=2338; tdlib_only_count=307
- tdlib_vs_tdesktop: changed_count=0; overlap_count=2634; tdesktop_only=null; tdlib_only=accessPointRule, bots.setBotSettings, help.configSimple, inputPeerPhotoFileLocationLegacy, inputStickerSetThumbLegacy, invokeWithApnsSecretPrefix, invokeWithBusinessConnectionPrefix, invokeWithGooglePlayIntegrityPrefix, invokeWithReCaptchaPrefix, ipPort, ipPortSecret
