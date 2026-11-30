---
title: "attachMenuPeerTypeBroadcast"
description: "No description provided by the pinned schema."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "attachMenuPeerTypeBroadcast"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
schema_source: "tdlib"
constructor_id: "0x7bfbdefc"
---

# `attachMenuPeerTypeBroadcast`

No description provided by the pinned schema.

## Signature

```tl
attachMenuPeerTypeBroadcast#7bfbdefc = AttachMenuPeerType;
```

## Result type

`AttachMenuPeerType`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| — | — | — | — | This declaration has no parameters. |

## Python binding

```python
from miniproto.raw.types import AttachMenuPeerTypeBroadcast
```

Public access: `miniproto.raw.types.AttachMenuPeerTypeBroadcast`.

## Class reference

```python
from miniproto.raw.types import AttachMenuPeerTypeBroadcast

# Refer to the raw constructor class without constructing it or calling Telegram
constructor_type = AttachMenuPeerTypeBroadcast
```

## Result family

[`AttachMenuPeerType`](/reference/telegram/types/results/attach-menu-peer-type/)

## Relationships

- Result family: [`AttachMenuPeerType`](/reference/telegram/types/results/attach-menu-peer-type/)
- Related constructors: [`attachMenuPeerTypeBotPM`](/reference/telegram/types/base/attach-menu-peer-type-bot-pm/), [`attachMenuPeerTypeChat`](/reference/telegram/types/base/attach-menu-peer-type-chat/), [`attachMenuPeerTypePM`](/reference/telegram/types/base/attach-menu-peer-type-pm/), [`attachMenuPeerTypeSameBotPM`](/reference/telegram/types/base/attach-menu-peer-type-same-bot-pm/)
- Accepted by: [`attachMenuBot`](/reference/telegram/types/base/attach-menu-bot/)

## Provenance

- structural source: `tdlib`
- canonical schema: https://raw.githubusercontent.com/tdlib/td/refs/heads/master/td/generate/scheme/telegram_api.tl
- prose merge precedence: TDLib → Telegram Desktop → Core JSON
- source note: Canonical structure is the pinned TDLib telegram_api.tl; Layer 234 comes only from the matching Telegram Desktop end-of-file marker; core.telegram.org inputs enrich documentation and RPC error metadata without overriding structure.

## Source-diff notes

- tdlib_vs_core: changed_count=77; core_only_count=18; overlap_count=2338; tdlib_only_count=307
- tdlib_vs_tdesktop: changed_count=0; overlap_count=2634; tdesktop_only=null; tdlib_only=accessPointRule, bots.setBotSettings, help.configSimple, inputPeerPhotoFileLocationLegacy, inputStickerSetThumbLegacy, invokeWithApnsSecretPrefix, invokeWithBusinessConnectionPrefix, invokeWithGooglePlayIntegrityPrefix, invokeWithReCaptchaPrefix, ipPort, ipPortSecret
