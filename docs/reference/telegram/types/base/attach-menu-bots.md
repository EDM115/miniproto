---
title: "attachMenuBots"
description: "No description provided by the pinned schema."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "attachMenuBots"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
schema_source: "tdlib"
constructor_id: "0x3c4301c0"
---

# `attachMenuBots`

No description provided by the pinned schema.

## Signature

```tl
attachMenuBots#3c4301c0 hash:long bots:Vector<AttachMenuBot> users:Vector<User> = AttachMenuBots;
```

## Result type

`AttachMenuBots`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| hash | long | — | — | No description provided by the pinned schema. |
| bots | Vector<AttachMenuBot> | — | — | No description provided by the pinned schema. |
| users | Vector<User> | — | — | No description provided by the pinned schema. |

## Python binding

```python
from miniproto.raw.types import AttachMenuBots
```

Public access: `miniproto.raw.types.AttachMenuBots`.

## Class reference

```python
from miniproto.raw.types import AttachMenuBots

# Refer to the raw constructor class without constructing it or calling Telegram
constructor_type = AttachMenuBots
```

## Result family

[`AttachMenuBots`](/reference/telegram/types/results/attach-menu-bots/)

## Relationships

- Result family: [`AttachMenuBots`](/reference/telegram/types/results/attach-menu-bots/)
- Related constructors: [`attachMenuBotsNotModified`](/reference/telegram/types/base/attach-menu-bots-not-modified/)
- Returned by: [`messages.getAttachMenuBots`](/reference/telegram/functions/messages/get-attach-menu-bots/)

## Provenance

- structural source: `tdlib`
- canonical schema: https://raw.githubusercontent.com/tdlib/td/refs/heads/master/td/generate/scheme/telegram_api.tl
- prose merge precedence: TDLib → Telegram Desktop → Core JSON
- source note: Canonical structure is the pinned TDLib telegram_api.tl; Layer 234 comes only from the matching Telegram Desktop end-of-file marker; core.telegram.org inputs enrich documentation and RPC error metadata without overriding structure.

## Source-diff notes

- tdlib_vs_core: changed_count=77; core_only_count=18; overlap_count=2338; tdlib_only_count=307
- tdlib_vs_tdesktop: changed_count=0; overlap_count=2634; tdesktop_only=null; tdlib_only=accessPointRule, bots.setBotSettings, help.configSimple, inputPeerPhotoFileLocationLegacy, inputStickerSetThumbLegacy, invokeWithApnsSecretPrefix, invokeWithBusinessConnectionPrefix, invokeWithGooglePlayIntegrityPrefix, invokeWithReCaptchaPrefix, ipPort, ipPortSecret
