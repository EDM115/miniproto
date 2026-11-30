---
title: "shareThemeBackdropOption"
description: "No description provided by the pinned schema."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "shareThemeBackdropOption"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
schema_source: "tdlib"
constructor_id: "0x45c1d652"
---

# `shareThemeBackdropOption`

No description provided by the pinned schema.

## Signature

```tl
shareThemeBackdropOption#45c1d652 backdrop_id:int name:string center_color:int edge_color:int pattern_color:int text_color:int = ShareThemeBackdropOption;
```

## Result type

`ShareThemeBackdropOption`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| backdrop_id | int | — | — | No description provided by the pinned schema. |
| name | string | — | — | No description provided by the pinned schema. |
| center_color | int | — | — | No description provided by the pinned schema. |
| edge_color | int | — | — | No description provided by the pinned schema. |
| pattern_color | int | — | — | No description provided by the pinned schema. |
| text_color | int | — | — | No description provided by the pinned schema. |

## Python binding

```python
from miniproto.raw.types import ShareThemeBackdropOption
```

Public access: `miniproto.raw.types.ShareThemeBackdropOption`.

## Class reference

```python
from miniproto.raw.types import ShareThemeBackdropOption

# Refer to the raw constructor class without constructing it or calling Telegram
constructor_type = ShareThemeBackdropOption
```

## Result family

[`ShareThemeBackdropOption`](/reference/telegram/types/results/share-theme-backdrop-option/)

## Relationships

- Result family: [`ShareThemeBackdropOption`](/reference/telegram/types/results/share-theme-backdrop-option/)
- Accepted by: [`shareThemeBackdrops`](/reference/telegram/types/base/share-theme-backdrops/)

## Provenance

- structural source: `tdlib`
- canonical schema: https://raw.githubusercontent.com/tdlib/td/refs/heads/master/td/generate/scheme/telegram_api.tl
- prose merge precedence: TDLib → Telegram Desktop → Core JSON
- source note: Canonical structure is the pinned TDLib telegram_api.tl; Layer 234 comes only from the matching Telegram Desktop end-of-file marker; core.telegram.org inputs enrich documentation and RPC error metadata without overriding structure.

## Source-diff notes

- tdlib_vs_core: changed_count=77; core_only_count=18; overlap_count=2338; tdlib_only_count=307
- tdlib_vs_tdesktop: changed_count=0; overlap_count=2634; tdesktop_only=null; tdlib_only=accessPointRule, bots.setBotSettings, help.configSimple, inputPeerPhotoFileLocationLegacy, inputStickerSetThumbLegacy, invokeWithApnsSecretPrefix, invokeWithBusinessConnectionPrefix, invokeWithGooglePlayIntegrityPrefix, invokeWithReCaptchaPrefix, ipPort, ipPortSecret
