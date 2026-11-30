---
title: "account.savedRingtone"
description: "No description provided by the pinned schema."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "account.savedRingtone"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "account"
schema_source: "tdlib"
constructor_id: "0xb7263f6d"
---

# `account.savedRingtone`

No description provided by the pinned schema.

## Signature

```tl
account.savedRingtone#b7263f6d = account.SavedRingtone;
```

## Result type

`account.SavedRingtone`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| — | — | — | — | This declaration has no parameters. |

## Python binding

```python
from miniproto.raw.types import AccountSavedRingtone
```

Public access: `miniproto.raw.types.AccountSavedRingtone`.

## Class reference

```python
from miniproto.raw.types import AccountSavedRingtone

# Refer to the raw constructor class without constructing it or calling Telegram
constructor_type = AccountSavedRingtone
```

## Result family

[`account.SavedRingtone`](/reference/telegram/types/results/account-saved-ringtone/)

## Relationships

- Result family: [`account.SavedRingtone`](/reference/telegram/types/results/account-saved-ringtone/)
- Related constructors: [`account.savedRingtoneConverted`](/reference/telegram/types/account/saved-ringtone-converted/)
- Returned by: [`account.saveRingtone`](/reference/telegram/functions/account/save-ringtone/)

## Provenance

- structural source: `tdlib`
- canonical schema: https://raw.githubusercontent.com/tdlib/td/refs/heads/master/td/generate/scheme/telegram_api.tl
- prose merge precedence: TDLib → Telegram Desktop → Core JSON
- source note: Canonical structure is the pinned TDLib telegram_api.tl; Layer 234 comes only from the matching Telegram Desktop end-of-file marker; core.telegram.org inputs enrich documentation and RPC error metadata without overriding structure.

## Source-diff notes

- tdlib_vs_core: changed_count=77; core_only_count=18; overlap_count=2338; tdlib_only_count=307
- tdlib_vs_tdesktop: changed_count=0; overlap_count=2634; tdesktop_only=null; tdlib_only=accessPointRule, bots.setBotSettings, help.configSimple, inputPeerPhotoFileLocationLegacy, inputStickerSetThumbLegacy, invokeWithApnsSecretPrefix, invokeWithBusinessConnectionPrefix, invokeWithGooglePlayIntegrityPrefix, invokeWithReCaptchaPrefix, ipPort, ipPortSecret
