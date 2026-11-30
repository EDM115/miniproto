---
title: "ephemeral.welcomeMessagesNotModified"
description: "No description provided by the pinned schema."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "ephemeral.welcomeMessagesNotModified"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "ephemeral"
schema_source: "tdlib"
constructor_id: "0x59ffdb31"
---

# `ephemeral.welcomeMessagesNotModified`

No description provided by the pinned schema.

## Signature

```tl
ephemeral.welcomeMessagesNotModified#59ffdb31 = ephemeral.WelcomeMessages;
```

## Result type

`ephemeral.WelcomeMessages`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| — | — | — | — | This declaration has no parameters. |

## Python binding

```python
from miniproto.raw.types import EphemeralWelcomeMessagesNotModified
```

Public access: `miniproto.raw.types.EphemeralWelcomeMessagesNotModified`.

## Class reference

```python
from miniproto.raw.types import EphemeralWelcomeMessagesNotModified

# Refer to the raw constructor class without constructing it or calling Telegram
constructor_type = EphemeralWelcomeMessagesNotModified
```

## Result family

[`ephemeral.WelcomeMessages`](/reference/telegram/types/results/ephemeral-welcome-messages/)

## Relationships

- Result family: [`ephemeral.WelcomeMessages`](/reference/telegram/types/results/ephemeral-welcome-messages/)
- Related constructors: [`ephemeral.welcomeMessages`](/reference/telegram/types/ephemeral/welcome-messages/)
- Returned by: [`ephemeral.getWelcomeMessages`](/reference/telegram/functions/ephemeral/get-welcome-messages/)

## Provenance

- structural source: `tdlib`
- canonical schema: https://raw.githubusercontent.com/tdlib/td/refs/heads/master/td/generate/scheme/telegram_api.tl
- prose merge precedence: TDLib → Telegram Desktop → Core JSON
- source note: Canonical structure is the pinned TDLib telegram_api.tl; Layer 234 comes only from the matching Telegram Desktop end-of-file marker; core.telegram.org inputs enrich documentation and RPC error metadata without overriding structure.

## Source-diff notes

- tdlib_vs_core: changed_count=77; core_only_count=18; overlap_count=2338; tdlib_only_count=307
- tdlib_vs_tdesktop: changed_count=0; overlap_count=2634; tdesktop_only=null; tdlib_only=accessPointRule, bots.setBotSettings, help.configSimple, inputPeerPhotoFileLocationLegacy, inputStickerSetThumbLegacy, invokeWithApnsSecretPrefix, invokeWithBusinessConnectionPrefix, invokeWithGooglePlayIntegrityPrefix, invokeWithReCaptchaPrefix, ipPort, ipPortSecret
