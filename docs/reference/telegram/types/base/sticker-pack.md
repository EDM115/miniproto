---
title: "stickerPack"
description: "No description provided by the pinned schema."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "stickerPack"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
schema_source: "tdlib"
constructor_id: "0x12b299d4"
---

# `stickerPack`

No description provided by the pinned schema.

## Signature

```tl
stickerPack#12b299d4 emoticon:string documents:Vector<long> = StickerPack;
```

## Result type

`StickerPack`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| emoticon | string | — | — | No description provided by the pinned schema. |
| documents | Vector<long> | — | — | No description provided by the pinned schema. |

## Python binding

```python
from miniproto.raw.types import StickerPack
```

Public access: `miniproto.raw.types.StickerPack`.

## Class reference

```python
from miniproto.raw.types import StickerPack

# Refer to the raw constructor class without constructing it or calling Telegram
constructor_type = StickerPack
```

## Result family

[`StickerPack`](/reference/telegram/types/results/sticker-pack/)

## Relationships

- Result family: [`StickerPack`](/reference/telegram/types/results/sticker-pack/)
- Accepted by: [`messages.favedStickers`](/reference/telegram/types/messages/faved-stickers/), [`messages.recentStickers`](/reference/telegram/types/messages/recent-stickers/), [`messages.stickerSet`](/reference/telegram/types/messages/sticker-set/), [`stickerSetFullCovered`](/reference/telegram/types/base/sticker-set-full-covered/)

## Provenance

- structural source: `tdlib`
- canonical schema: https://raw.githubusercontent.com/tdlib/td/refs/heads/master/td/generate/scheme/telegram_api.tl
- prose merge precedence: TDLib → Telegram Desktop → Core JSON
- source note: Canonical structure is the pinned TDLib telegram_api.tl; Layer 234 comes only from the matching Telegram Desktop end-of-file marker; core.telegram.org inputs enrich documentation and RPC error metadata without overriding structure.

## Source-diff notes

- tdlib_vs_core: changed_count=77; core_only_count=18; overlap_count=2338; tdlib_only_count=307
- tdlib_vs_tdesktop: changed_count=0; overlap_count=2634; tdesktop_only=null; tdlib_only=accessPointRule, bots.setBotSettings, help.configSimple, inputPeerPhotoFileLocationLegacy, inputStickerSetThumbLegacy, invokeWithApnsSecretPrefix, invokeWithBusinessConnectionPrefix, invokeWithGooglePlayIntegrityPrefix, invokeWithReCaptchaPrefix, ipPort, ipPortSecret
