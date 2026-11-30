---
title: "inputGameID"
description: "No description provided by the pinned schema."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "inputGameID"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
schema_source: "tdlib"
constructor_id: "0x032c3e77"
---

# `inputGameID`

No description provided by the pinned schema.

## Signature

```tl
inputGameID#032c3e77 id:long access_hash:long = InputGame;
```

## Result type

`InputGame`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| id | long | — | — | No description provided by the pinned schema. |
| access_hash | long | — | — | No description provided by the pinned schema. |

## Python binding

```python
from miniproto.raw.types import InputGameID
```

Public access: `miniproto.raw.types.InputGameID`.

## Class reference

```python
from miniproto.raw.types import InputGameID

# Refer to the raw constructor class without constructing it or calling Telegram
constructor_type = InputGameID
```

## Result family

[`InputGame`](/reference/telegram/types/results/input-game/)

## Relationships

- Result family: [`InputGame`](/reference/telegram/types/results/input-game/)
- Related constructors: [`inputGameShortName`](/reference/telegram/types/base/input-game-short-name/)
- Accepted by: [`inputMediaGame`](/reference/telegram/types/base/input-media-game/)

## Provenance

- structural source: `tdlib`
- canonical schema: https://raw.githubusercontent.com/tdlib/td/refs/heads/master/td/generate/scheme/telegram_api.tl
- prose merge precedence: TDLib → Telegram Desktop → Core JSON
- source note: Canonical structure is the pinned TDLib telegram_api.tl; Layer 234 comes only from the matching Telegram Desktop end-of-file marker; core.telegram.org inputs enrich documentation and RPC error metadata without overriding structure.

## Source-diff notes

- tdlib_vs_core: changed_count=77; core_only_count=18; overlap_count=2338; tdlib_only_count=307
- tdlib_vs_tdesktop: changed_count=0; overlap_count=2634; tdesktop_only=null; tdlib_only=accessPointRule, bots.setBotSettings, help.configSimple, inputPeerPhotoFileLocationLegacy, inputStickerSetThumbLegacy, invokeWithApnsSecretPrefix, invokeWithBusinessConnectionPrefix, invokeWithGooglePlayIntegrityPrefix, invokeWithReCaptchaPrefix, ipPort, ipPortSecret
