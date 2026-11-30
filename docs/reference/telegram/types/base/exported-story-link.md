---
title: "exportedStoryLink"
description: "No description provided by the pinned schema."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "exportedStoryLink"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
schema_source: "tdlib"
constructor_id: "0x3fc9053b"
---

# `exportedStoryLink`

No description provided by the pinned schema.

## Signature

```tl
exportedStoryLink#3fc9053b link:string = ExportedStoryLink;
```

## Result type

`ExportedStoryLink`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| link | string | — | — | No description provided by the pinned schema. |

## Python binding

```python
from miniproto.raw.types import ExportedStoryLink
```

Public access: `miniproto.raw.types.ExportedStoryLink`.

## Class reference

```python
from miniproto.raw.types import ExportedStoryLink

# Refer to the raw constructor class without constructing it or calling Telegram
constructor_type = ExportedStoryLink
```

## Result family

[`ExportedStoryLink`](/reference/telegram/types/results/exported-story-link/)

## Relationships

- Result family: [`ExportedStoryLink`](/reference/telegram/types/results/exported-story-link/)
- Returned by: [`stories.exportStoryLink`](/reference/telegram/functions/stories/export-story-link/)

## Provenance

- structural source: `tdlib`
- canonical schema: https://raw.githubusercontent.com/tdlib/td/refs/heads/master/td/generate/scheme/telegram_api.tl
- prose merge precedence: TDLib → Telegram Desktop → Core JSON
- source note: Canonical structure is the pinned TDLib telegram_api.tl; Layer 234 comes only from the matching Telegram Desktop end-of-file marker; core.telegram.org inputs enrich documentation and RPC error metadata without overriding structure.

## Source-diff notes

- tdlib_vs_core: changed_count=77; core_only_count=18; overlap_count=2338; tdlib_only_count=307
- tdlib_vs_tdesktop: changed_count=0; overlap_count=2634; tdesktop_only=null; tdlib_only=accessPointRule, bots.setBotSettings, help.configSimple, inputPeerPhotoFileLocationLegacy, inputStickerSetThumbLegacy, invokeWithApnsSecretPrefix, invokeWithBusinessConnectionPrefix, invokeWithGooglePlayIntegrityPrefix, invokeWithReCaptchaPrefix, ipPort, ipPortSecret
