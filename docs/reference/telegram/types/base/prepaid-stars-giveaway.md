---
title: "prepaidStarsGiveaway"
description: "No description provided by the pinned schema."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "prepaidStarsGiveaway"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
schema_source: "tdlib"
constructor_id: "0x9a9d77e0"
---

# `prepaidStarsGiveaway`

No description provided by the pinned schema.

## Signature

```tl
prepaidStarsGiveaway#9a9d77e0 id:long stars:long quantity:int boosts:int date:int = PrepaidGiveaway;
```

## Result type

`PrepaidGiveaway`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| id | long | — | — | No description provided by the pinned schema. |
| stars | long | — | — | No description provided by the pinned schema. |
| quantity | int | — | — | No description provided by the pinned schema. |
| boosts | int | — | — | No description provided by the pinned schema. |
| date | int | — | — | No description provided by the pinned schema. |

## Python binding

```python
from miniproto.raw.types import PrepaidStarsGiveaway
```

Public access: `miniproto.raw.types.PrepaidStarsGiveaway`.

## Class reference

```python
from miniproto.raw.types import PrepaidStarsGiveaway

# Refer to the raw constructor class without constructing it or calling Telegram
constructor_type = PrepaidStarsGiveaway
```

## Result family

[`PrepaidGiveaway`](/reference/telegram/types/results/prepaid-giveaway/)

## Relationships

- Result family: [`PrepaidGiveaway`](/reference/telegram/types/results/prepaid-giveaway/)
- Related constructors: [`prepaidGiveaway`](/reference/telegram/types/base/prepaid-giveaway/)
- Accepted by: [`premium.boostsStatus`](/reference/telegram/types/premium/boosts-status/)

## Provenance

- structural source: `tdlib`
- canonical schema: https://raw.githubusercontent.com/tdlib/td/refs/heads/master/td/generate/scheme/telegram_api.tl
- prose merge precedence: TDLib → Telegram Desktop → Core JSON
- source note: Canonical structure is the pinned TDLib telegram_api.tl; Layer 234 comes only from the matching Telegram Desktop end-of-file marker; core.telegram.org inputs enrich documentation and RPC error metadata without overriding structure.

## Source-diff notes

- tdlib_vs_core: changed_count=77; core_only_count=18; overlap_count=2338; tdlib_only_count=307
- tdlib_vs_tdesktop: changed_count=0; overlap_count=2634; tdesktop_only=null; tdlib_only=accessPointRule, bots.setBotSettings, help.configSimple, inputPeerPhotoFileLocationLegacy, inputStickerSetThumbLegacy, invokeWithApnsSecretPrefix, invokeWithBusinessConnectionPrefix, invokeWithGooglePlayIntegrityPrefix, invokeWithReCaptchaPrefix, ipPort, ipPortSecret
