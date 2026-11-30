---
title: "secureValueErrorData"
description: "No description provided by the pinned schema."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "secureValueErrorData"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
schema_source: "tdlib"
constructor_id: "0xe8a40bd9"
---

# `secureValueErrorData`

No description provided by the pinned schema.

## Signature

```tl
secureValueErrorData#e8a40bd9 type:SecureValueType data_hash:bytes field:string text:string = SecureValueError;
```

## Result type

`SecureValueError`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| type | SecureValueType | — | — | No description provided by the pinned schema. |
| data_hash | bytes | — | — | No description provided by the pinned schema. |
| field | string | — | — | No description provided by the pinned schema. |
| text | string | — | — | No description provided by the pinned schema. |

## Python binding

```python
from miniproto.raw.types import SecureValueErrorData
```

Public access: `miniproto.raw.types.SecureValueErrorData`.

## Class reference

```python
from miniproto.raw.types import SecureValueErrorData

# Refer to the raw constructor class without constructing it or calling Telegram
constructor_type = SecureValueErrorData
```

## Result family

[`SecureValueError`](/reference/telegram/types/results/secure-value-error/)

## Relationships

- Result family: [`SecureValueError`](/reference/telegram/types/results/secure-value-error/)
- Related constructors: [`secureValueError`](/reference/telegram/types/base/secure-value-error/), [`secureValueErrorFile`](/reference/telegram/types/base/secure-value-error-file/), [`secureValueErrorFiles`](/reference/telegram/types/base/secure-value-error-files/), [`secureValueErrorFrontSide`](/reference/telegram/types/base/secure-value-error-front-side/), [`secureValueErrorReverseSide`](/reference/telegram/types/base/secure-value-error-reverse-side/), [`secureValueErrorSelfie`](/reference/telegram/types/base/secure-value-error-selfie/), [`secureValueErrorTranslationFile`](/reference/telegram/types/base/secure-value-error-translation-file/), [`secureValueErrorTranslationFiles`](/reference/telegram/types/base/secure-value-error-translation-files/)
- Accepted by: [`users.setSecureValueErrors`](/reference/telegram/functions/users/set-secure-value-errors/), [`account.authorizationForm`](/reference/telegram/types/account/authorization-form/)

## Provenance

- structural source: `tdlib`
- canonical schema: https://raw.githubusercontent.com/tdlib/td/refs/heads/master/td/generate/scheme/telegram_api.tl
- prose merge precedence: TDLib → Telegram Desktop → Core JSON
- source note: Canonical structure is the pinned TDLib telegram_api.tl; Layer 234 comes only from the matching Telegram Desktop end-of-file marker; core.telegram.org inputs enrich documentation and RPC error metadata without overriding structure.

## Source-diff notes

- tdlib_vs_core: changed_count=77; core_only_count=18; overlap_count=2338; tdlib_only_count=307
- tdlib_vs_tdesktop: changed_count=0; overlap_count=2634; tdesktop_only=null; tdlib_only=accessPointRule, bots.setBotSettings, help.configSimple, inputPeerPhotoFileLocationLegacy, inputStickerSetThumbLegacy, invokeWithApnsSecretPrefix, invokeWithBusinessConnectionPrefix, invokeWithGooglePlayIntegrityPrefix, invokeWithReCaptchaPrefix, ipPort, ipPortSecret
