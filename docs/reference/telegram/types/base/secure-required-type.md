---
title: "secureRequiredType"
description: "No description provided by the pinned schema."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "secureRequiredType"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
schema_source: "tdlib"
constructor_id: "0x829d99da"
---

# `secureRequiredType`

No description provided by the pinned schema.

## Signature

```tl
secureRequiredType#829d99da flags:# native_names:flags.0?true selfie_required:flags.1?true translation_required:flags.2?true type:SecureValueType = SecureRequiredType;
```

## Result type

`SecureRequiredType`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — | No description provided by the pinned schema. |
| native_names | flags.0?true | flags.0 | — | No description provided by the pinned schema. |
| selfie_required | flags.1?true | flags.1 | — | No description provided by the pinned schema. |
| translation_required | flags.2?true | flags.2 | — | No description provided by the pinned schema. |
| type | SecureValueType | — | — | No description provided by the pinned schema. |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| native_names | 0 | Controlled by `flags`; present when this bit is set. |
| selfie_required | 1 | Controlled by `flags`; present when this bit is set. |
| translation_required | 2 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import SecureRequiredType
```

Public access: `miniproto.raw.types.SecureRequiredType`.

## Class reference

```python
from miniproto.raw.types import SecureRequiredType

# Refer to the raw constructor class without constructing it or calling Telegram
constructor_type = SecureRequiredType
```

## Result family

[`SecureRequiredType`](/reference/telegram/types/results/secure-required-type/)

## Relationships

- Result family: [`SecureRequiredType`](/reference/telegram/types/results/secure-required-type/)
- Related constructors: [`secureRequiredTypeOneOf`](/reference/telegram/types/base/secure-required-type-one-of/)
- Accepted by: [`account.authorizationForm`](/reference/telegram/types/account/authorization-form/), [`secureRequiredTypeOneOf`](/reference/telegram/types/base/secure-required-type-one-of/)

## Provenance

- structural source: `tdlib`
- canonical schema: https://raw.githubusercontent.com/tdlib/td/refs/heads/master/td/generate/scheme/telegram_api.tl
- prose merge precedence: TDLib → Telegram Desktop → Core JSON
- source note: Canonical structure is the pinned TDLib telegram_api.tl; Layer 234 comes only from the matching Telegram Desktop end-of-file marker; core.telegram.org inputs enrich documentation and RPC error metadata without overriding structure.

## Source-diff notes

- tdlib_vs_core: changed_count=77; core_only_count=18; overlap_count=2338; tdlib_only_count=307
- tdlib_vs_tdesktop: changed_count=0; overlap_count=2634; tdesktop_only=null; tdlib_only=accessPointRule, bots.setBotSettings, help.configSimple, inputPeerPhotoFileLocationLegacy, inputStickerSetThumbLegacy, invokeWithApnsSecretPrefix, invokeWithBusinessConnectionPrefix, invokeWithGooglePlayIntegrityPrefix, invokeWithReCaptchaPrefix, ipPort, ipPortSecret
