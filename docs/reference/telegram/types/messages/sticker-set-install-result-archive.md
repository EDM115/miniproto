---
title: "messages.stickerSetInstallResultArchive"
description: "No description provided by the pinned schema."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "messages.stickerSetInstallResultArchive"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
schema_source: "tdlib"
constructor_id: "0x35e410a8"
---

# `messages.stickerSetInstallResultArchive`

No description provided by the pinned schema.

## Signature

```tl
messages.stickerSetInstallResultArchive#35e410a8 sets:Vector<StickerSetCovered> = messages.StickerSetInstallResult;
```

## Result type

`messages.StickerSetInstallResult`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| sets | Vector<StickerSetCovered> | — | — | No description provided by the pinned schema. |

## Python binding

```python
from miniproto.raw.types import MessagesStickerSetInstallResultArchive
```

Public access: `miniproto.raw.types.MessagesStickerSetInstallResultArchive`.

## Class reference

```python
from miniproto.raw.types import MessagesStickerSetInstallResultArchive

# Refer to the raw constructor class without constructing it or calling Telegram
constructor_type = MessagesStickerSetInstallResultArchive
```

## Result family

[`messages.StickerSetInstallResult`](/reference/telegram/types/results/messages-sticker-set-install-result/)

## Relationships

- Result family: [`messages.StickerSetInstallResult`](/reference/telegram/types/results/messages-sticker-set-install-result/)
- Related constructors: [`messages.stickerSetInstallResultSuccess`](/reference/telegram/types/messages/sticker-set-install-result-success/)
- Returned by: [`messages.installStickerSet`](/reference/telegram/functions/messages/install-sticker-set/)

## Provenance

- structural source: `tdlib`
- canonical schema: https://raw.githubusercontent.com/tdlib/td/refs/heads/master/td/generate/scheme/telegram_api.tl
- prose merge precedence: TDLib → Telegram Desktop → Core JSON
- source note: Canonical structure is the pinned TDLib telegram_api.tl; Layer 234 comes only from the matching Telegram Desktop end-of-file marker; core.telegram.org inputs enrich documentation and RPC error metadata without overriding structure.

## Source-diff notes

- tdlib_vs_core: changed_count=77; core_only_count=18; overlap_count=2338; tdlib_only_count=307
- tdlib_vs_tdesktop: changed_count=0; overlap_count=2634; tdesktop_only=null; tdlib_only=accessPointRule, bots.setBotSettings, help.configSimple, inputPeerPhotoFileLocationLegacy, inputStickerSetThumbLegacy, invokeWithApnsSecretPrefix, invokeWithBusinessConnectionPrefix, invokeWithGooglePlayIntegrityPrefix, invokeWithReCaptchaPrefix, ipPort, ipPortSecret
