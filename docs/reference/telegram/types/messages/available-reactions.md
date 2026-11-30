---
title: "messages.availableReactions"
description: "No description provided by the pinned schema."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "messages.availableReactions"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
schema_source: "tdlib"
constructor_id: "0x768e3aad"
---

# `messages.availableReactions`

No description provided by the pinned schema.

## Signature

```tl
messages.availableReactions#768e3aad hash:int reactions:Vector<AvailableReaction> = messages.AvailableReactions;
```

## Result type

`messages.AvailableReactions`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| hash | int | — | — | No description provided by the pinned schema. |
| reactions | Vector<AvailableReaction> | — | — | No description provided by the pinned schema. |

## Python binding

```python
from miniproto.raw.types import MessagesAvailableReactions
```

Public access: `miniproto.raw.types.MessagesAvailableReactions`.

## Class reference

```python
from miniproto.raw.types import MessagesAvailableReactions

# Refer to the raw constructor class without constructing it or calling Telegram
constructor_type = MessagesAvailableReactions
```

## Result family

[`messages.AvailableReactions`](/reference/telegram/types/results/messages-available-reactions/)

## Relationships

- Result family: [`messages.AvailableReactions`](/reference/telegram/types/results/messages-available-reactions/)
- Related constructors: [`messages.availableReactionsNotModified`](/reference/telegram/types/messages/available-reactions-not-modified/)
- Returned by: [`messages.getAvailableReactions`](/reference/telegram/functions/messages/get-available-reactions/)

## Provenance

- structural source: `tdlib`
- canonical schema: https://raw.githubusercontent.com/tdlib/td/refs/heads/master/td/generate/scheme/telegram_api.tl
- prose merge precedence: TDLib → Telegram Desktop → Core JSON
- source note: Canonical structure is the pinned TDLib telegram_api.tl; Layer 234 comes only from the matching Telegram Desktop end-of-file marker; core.telegram.org inputs enrich documentation and RPC error metadata without overriding structure.

## Source-diff notes

- tdlib_vs_core: changed_count=77; core_only_count=18; overlap_count=2338; tdlib_only_count=307
- tdlib_vs_tdesktop: changed_count=0; overlap_count=2634; tdesktop_only=null; tdlib_only=accessPointRule, bots.setBotSettings, help.configSimple, inputPeerPhotoFileLocationLegacy, inputStickerSetThumbLegacy, invokeWithApnsSecretPrefix, invokeWithBusinessConnectionPrefix, invokeWithGooglePlayIntegrityPrefix, invokeWithReCaptchaPrefix, ipPort, ipPortSecret
