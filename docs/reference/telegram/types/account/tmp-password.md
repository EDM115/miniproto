---
title: "account.tmpPassword"
description: "No description provided by the pinned schema."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "account.tmpPassword"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "account"
schema_source: "tdlib"
constructor_id: "0xdb64fd34"
---

# `account.tmpPassword`

No description provided by the pinned schema.

## Signature

```tl
account.tmpPassword#db64fd34 tmp_password:bytes valid_until:int = account.TmpPassword;
```

## Result type

`account.TmpPassword`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| tmp_password | bytes | — | — | No description provided by the pinned schema. |
| valid_until | int | — | — | No description provided by the pinned schema. |

## Python binding

```python
from miniproto.raw.types import AccountTmpPassword
```

Public access: `miniproto.raw.types.AccountTmpPassword`.

## Class reference

```python
from miniproto.raw.types import AccountTmpPassword

# Refer to the raw constructor class without constructing it or calling Telegram
constructor_type = AccountTmpPassword
```

## Result family

[`account.TmpPassword`](/reference/telegram/types/results/account-tmp-password/)

## Relationships

- Result family: [`account.TmpPassword`](/reference/telegram/types/results/account-tmp-password/)
- Returned by: [`account.getTmpPassword`](/reference/telegram/functions/account/get-tmp-password/)

## Provenance

- structural source: `tdlib`
- canonical schema: https://raw.githubusercontent.com/tdlib/td/refs/heads/master/td/generate/scheme/telegram_api.tl
- prose merge precedence: TDLib → Telegram Desktop → Core JSON
- source note: Canonical structure is the pinned TDLib telegram_api.tl; Layer 234 comes only from the matching Telegram Desktop end-of-file marker; core.telegram.org inputs enrich documentation and RPC error metadata without overriding structure.

## Source-diff notes

- tdlib_vs_core: changed_count=77; core_only_count=18; overlap_count=2338; tdlib_only_count=307
- tdlib_vs_tdesktop: changed_count=0; overlap_count=2634; tdesktop_only=null; tdlib_only=accessPointRule, bots.setBotSettings, help.configSimple, inputPeerPhotoFileLocationLegacy, inputStickerSetThumbLegacy, invokeWithApnsSecretPrefix, invokeWithBusinessConnectionPrefix, invokeWithGooglePlayIntegrityPrefix, invokeWithReCaptchaPrefix, ipPort, ipPortSecret
