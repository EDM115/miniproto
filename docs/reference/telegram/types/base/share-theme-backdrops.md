---
title: "shareThemeBackdrops"
description: "No description provided by the pinned schema."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "shareThemeBackdrops"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
schema_source: "tdlib"
constructor_id: "0xaaeadce0"
---

# `shareThemeBackdrops`

No description provided by the pinned schema.

## Signature

```tl
shareThemeBackdrops#aaeadce0 hash:int backdrops:Vector<ShareThemeBackdropOption> = ShareThemeBackdrops;
```

## Result type

`ShareThemeBackdrops`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| hash | int | — | — | No description provided by the pinned schema. |
| backdrops | Vector<ShareThemeBackdropOption> | — | — | No description provided by the pinned schema. |

## Python binding

```python
from miniproto.raw.types import ShareThemeBackdrops
```

Public access: `miniproto.raw.types.ShareThemeBackdrops`.

## Class reference

```python
from miniproto.raw.types import ShareThemeBackdrops

# Refer to the raw constructor class without constructing it or calling Telegram
constructor_type = ShareThemeBackdrops
```

## Result family

[`ShareThemeBackdrops`](/reference/telegram/types/results/share-theme-backdrops/)

## Relationships

- Result family: [`ShareThemeBackdrops`](/reference/telegram/types/results/share-theme-backdrops/)
- Related constructors: [`shareThemeBackdropsNotModified`](/reference/telegram/types/base/share-theme-backdrops-not-modified/)
- Returned by: [`messages.getShareThemeBackdrops`](/reference/telegram/functions/messages/get-share-theme-backdrops/)

## Provenance

- structural source: `tdlib`
- canonical schema: https://raw.githubusercontent.com/tdlib/td/refs/heads/master/td/generate/scheme/telegram_api.tl
- prose merge precedence: TDLib → Telegram Desktop → Core JSON
- source note: Canonical structure is the pinned TDLib telegram_api.tl; Layer 234 comes only from the matching Telegram Desktop end-of-file marker; core.telegram.org inputs enrich documentation and RPC error metadata without overriding structure.

## Source-diff notes

- tdlib_vs_core: changed_count=77; core_only_count=18; overlap_count=2338; tdlib_only_count=307
- tdlib_vs_tdesktop: changed_count=0; overlap_count=2634; tdesktop_only=null; tdlib_only=accessPointRule, bots.setBotSettings, help.configSimple, inputPeerPhotoFileLocationLegacy, inputStickerSetThumbLegacy, invokeWithApnsSecretPrefix, invokeWithBusinessConnectionPrefix, invokeWithGooglePlayIntegrityPrefix, invokeWithReCaptchaPrefix, ipPort, ipPortSecret
