---
title: "businessGreetingMessage"
description: "No description provided by the pinned schema."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "businessGreetingMessage"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
schema_source: "tdlib"
constructor_id: "0xe519abab"
---

# `businessGreetingMessage`

No description provided by the pinned schema.

## Signature

```tl
businessGreetingMessage#e519abab shortcut_id:int recipients:BusinessRecipients no_activity_days:int = BusinessGreetingMessage;
```

## Result type

`BusinessGreetingMessage`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| shortcut_id | int | — | — | No description provided by the pinned schema. |
| recipients | BusinessRecipients | — | — | No description provided by the pinned schema. |
| no_activity_days | int | — | — | No description provided by the pinned schema. |

## Python binding

```python
from miniproto.raw.types import BusinessGreetingMessage
```

Public access: `miniproto.raw.types.BusinessGreetingMessage`.

## Class reference

```python
from miniproto.raw.types import BusinessGreetingMessage

# Refer to the raw constructor class without constructing it or calling Telegram
constructor_type = BusinessGreetingMessage
```

## Result family

[`BusinessGreetingMessage`](/reference/telegram/types/results/business-greeting-message/)

## Relationships

- Result family: [`BusinessGreetingMessage`](/reference/telegram/types/results/business-greeting-message/)
- Accepted by: [`userFull`](/reference/telegram/types/base/user-full/)

## Provenance

- structural source: `tdlib`
- canonical schema: https://raw.githubusercontent.com/tdlib/td/refs/heads/master/td/generate/scheme/telegram_api.tl
- prose merge precedence: TDLib → Telegram Desktop → Core JSON
- source note: Canonical structure is the pinned TDLib telegram_api.tl; Layer 234 comes only from the matching Telegram Desktop end-of-file marker; core.telegram.org inputs enrich documentation and RPC error metadata without overriding structure.

## Source-diff notes

- tdlib_vs_core: changed_count=77; core_only_count=18; overlap_count=2338; tdlib_only_count=307
- tdlib_vs_tdesktop: changed_count=0; overlap_count=2634; tdesktop_only=null; tdlib_only=accessPointRule, bots.setBotSettings, help.configSimple, inputPeerPhotoFileLocationLegacy, inputStickerSetThumbLegacy, invokeWithApnsSecretPrefix, invokeWithBusinessConnectionPrefix, invokeWithGooglePlayIntegrityPrefix, invokeWithReCaptchaPrefix, ipPort, ipPortSecret
