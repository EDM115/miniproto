---
title: "secureCredentialsEncrypted"
description: "No description provided by the pinned schema."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "secureCredentialsEncrypted"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
schema_source: "tdlib"
constructor_id: "0x33f0ea47"
---

# `secureCredentialsEncrypted`

No description provided by the pinned schema.

## Signature

```tl
secureCredentialsEncrypted#33f0ea47 data:bytes hash:bytes secret:bytes = SecureCredentialsEncrypted;
```

## Result type

`SecureCredentialsEncrypted`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| data | bytes | — | — | No description provided by the pinned schema. |
| hash | bytes | — | — | No description provided by the pinned schema. |
| secret | bytes | — | — | No description provided by the pinned schema. |

## Python binding

```python
from miniproto.raw.types import SecureCredentialsEncrypted
```

Public access: `miniproto.raw.types.SecureCredentialsEncrypted`.

## Class reference

```python
from miniproto.raw.types import SecureCredentialsEncrypted

# Refer to the raw constructor class without constructing it or calling Telegram
constructor_type = SecureCredentialsEncrypted
```

## Result family

[`SecureCredentialsEncrypted`](/reference/telegram/types/results/secure-credentials-encrypted/)

## Relationships

- Result family: [`SecureCredentialsEncrypted`](/reference/telegram/types/results/secure-credentials-encrypted/)
- Accepted by: [`account.acceptAuthorization`](/reference/telegram/functions/account/accept-authorization/), [`messageActionSecureValuesSentMe`](/reference/telegram/types/base/message-action-secure-values-sent-me/)

## Provenance

- structural source: `tdlib`
- canonical schema: https://raw.githubusercontent.com/tdlib/td/refs/heads/master/td/generate/scheme/telegram_api.tl
- prose merge precedence: TDLib → Telegram Desktop → Core JSON
- source note: Canonical structure is the pinned TDLib telegram_api.tl; Layer 234 comes only from the matching Telegram Desktop end-of-file marker; core.telegram.org inputs enrich documentation and RPC error metadata without overriding structure.

## Source-diff notes

- tdlib_vs_core: changed_count=77; core_only_count=18; overlap_count=2338; tdlib_only_count=307
- tdlib_vs_tdesktop: changed_count=0; overlap_count=2634; tdesktop_only=null; tdlib_only=accessPointRule, bots.setBotSettings, help.configSimple, inputPeerPhotoFileLocationLegacy, inputStickerSetThumbLegacy, invokeWithApnsSecretPrefix, invokeWithBusinessConnectionPrefix, invokeWithGooglePlayIntegrityPrefix, invokeWithReCaptchaPrefix, ipPort, ipPortSecret
