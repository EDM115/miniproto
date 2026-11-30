---
title: "auth.codeTypeSms"
description: "No description provided by the pinned schema."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "auth.codeTypeSms"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "auth"
schema_source: "tdlib"
constructor_id: "0x72a3158c"
---

# `auth.codeTypeSms`

No description provided by the pinned schema.

## Signature

```tl
auth.codeTypeSms#72a3158c = auth.CodeType;
```

## Result type

`auth.CodeType`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| — | — | — | — | This declaration has no parameters. |

## Python binding

```python
from miniproto.raw.types import AuthCodeTypeSms
```

Public access: `miniproto.raw.types.AuthCodeTypeSms`.

## Class reference

```python
from miniproto.raw.types import AuthCodeTypeSms

# Refer to the raw constructor class without constructing it or calling Telegram
constructor_type = AuthCodeTypeSms
```

## Result family

[`auth.CodeType`](/reference/telegram/types/results/auth-code-type/)

## Relationships

- Result family: [`auth.CodeType`](/reference/telegram/types/results/auth-code-type/)
- Related constructors: [`auth.codeTypeCall`](/reference/telegram/types/auth/code-type-call/), [`auth.codeTypeFlashCall`](/reference/telegram/types/auth/code-type-flash-call/), [`auth.codeTypeFragmentSms`](/reference/telegram/types/auth/code-type-fragment-sms/), [`auth.codeTypeMissedCall`](/reference/telegram/types/auth/code-type-missed-call/)
- Accepted by: [`auth.sentCode`](/reference/telegram/types/auth/sent-code/)

## Provenance

- structural source: `tdlib`
- canonical schema: https://raw.githubusercontent.com/tdlib/td/refs/heads/master/td/generate/scheme/telegram_api.tl
- prose merge precedence: TDLib → Telegram Desktop → Core JSON
- source note: Canonical structure is the pinned TDLib telegram_api.tl; Layer 234 comes only from the matching Telegram Desktop end-of-file marker; core.telegram.org inputs enrich documentation and RPC error metadata without overriding structure.

## Source-diff notes

- tdlib_vs_core: changed_count=77; core_only_count=18; overlap_count=2338; tdlib_only_count=307
- tdlib_vs_tdesktop: changed_count=0; overlap_count=2634; tdesktop_only=null; tdlib_only=accessPointRule, bots.setBotSettings, help.configSimple, inputPeerPhotoFileLocationLegacy, inputStickerSetThumbLegacy, invokeWithApnsSecretPrefix, invokeWithBusinessConnectionPrefix, invokeWithGooglePlayIntegrityPrefix, invokeWithReCaptchaPrefix, ipPort, ipPortSecret
