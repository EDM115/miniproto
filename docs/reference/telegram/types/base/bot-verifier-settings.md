---
title: "botVerifierSettings"
description: "No description provided by the pinned schema."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "botVerifierSettings"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
schema_source: "tdlib"
constructor_id: "0xa12aefff"
---

# `botVerifierSettings`

No description provided by the pinned schema.

## Signature

```tl
botVerifierSettings#a12aefff flags:# can_modify_custom_description:flags.1?true icon:long company:string custom_description:flags.0?TextWithEntities = BotVerifierSettings;
```

## Result type

`BotVerifierSettings`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — | No description provided by the pinned schema. |
| can_modify_custom_description | flags.1?true | flags.1 | — | No description provided by the pinned schema. |
| icon | long | — | — | No description provided by the pinned schema. |
| company | string | — | — | No description provided by the pinned schema. |
| custom_description | flags.0?TextWithEntities | flags.0 | — | No description provided by the pinned schema. |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| can_modify_custom_description | 1 | Controlled by `flags`; present when this bit is set. |
| custom_description | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import BotVerifierSettings
```

Public access: `miniproto.raw.types.BotVerifierSettings`.

## Class reference

```python
from miniproto.raw.types import BotVerifierSettings

# Refer to the raw constructor class without constructing it or calling Telegram
constructor_type = BotVerifierSettings
```

## Result family

[`BotVerifierSettings`](/reference/telegram/types/results/bot-verifier-settings/)

## Relationships

- Result family: [`BotVerifierSettings`](/reference/telegram/types/results/bot-verifier-settings/)
- Accepted by: [`botInfo`](/reference/telegram/types/base/bot-info/)

## Provenance

- structural source: `tdlib`
- canonical schema: https://raw.githubusercontent.com/tdlib/td/refs/heads/master/td/generate/scheme/telegram_api.tl
- prose merge precedence: TDLib → Telegram Desktop → Core JSON
- source note: Canonical structure is the pinned TDLib telegram_api.tl; Layer 234 comes only from the matching Telegram Desktop end-of-file marker; core.telegram.org inputs enrich documentation and RPC error metadata without overriding structure.

## Source-diff notes

- tdlib_vs_core: changed_count=77; core_only_count=18; overlap_count=2338; tdlib_only_count=307
- tdlib_vs_tdesktop: changed_count=0; overlap_count=2634; tdesktop_only=null; tdlib_only=accessPointRule, bots.setBotSettings, help.configSimple, inputPeerPhotoFileLocationLegacy, inputStickerSetThumbLegacy, invokeWithApnsSecretPrefix, invokeWithBusinessConnectionPrefix, invokeWithGooglePlayIntegrityPrefix, invokeWithReCaptchaPrefix, ipPort, ipPortSecret
