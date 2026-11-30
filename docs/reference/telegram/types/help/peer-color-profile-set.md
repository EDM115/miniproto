---
title: "help.peerColorProfileSet"
description: "No description provided by the pinned schema."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "help.peerColorProfileSet"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "help"
schema_source: "tdlib"
constructor_id: "0x767d61eb"
---

# `help.peerColorProfileSet`

No description provided by the pinned schema.

## Signature

```tl
help.peerColorProfileSet#767d61eb palette_colors:Vector<int> bg_colors:Vector<int> story_colors:Vector<int> = help.PeerColorSet;
```

## Result type

`help.PeerColorSet`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| palette_colors | Vector<int> | — | — | No description provided by the pinned schema. |
| bg_colors | Vector<int> | — | — | No description provided by the pinned schema. |
| story_colors | Vector<int> | — | — | No description provided by the pinned schema. |

## Python binding

```python
from miniproto.raw.types import HelpPeerColorProfileSet
```

Public access: `miniproto.raw.types.HelpPeerColorProfileSet`.

## Class reference

```python
from miniproto.raw.types import HelpPeerColorProfileSet

# Refer to the raw constructor class without constructing it or calling Telegram
constructor_type = HelpPeerColorProfileSet
```

## Result family

[`help.PeerColorSet`](/reference/telegram/types/results/help-peer-color-set/)

## Relationships

- Result family: [`help.PeerColorSet`](/reference/telegram/types/results/help-peer-color-set/)
- Related constructors: [`help.peerColorSet`](/reference/telegram/types/help/peer-color-set/)
- Accepted by: [`help.peerColorOption`](/reference/telegram/types/help/peer-color-option/)

## Provenance

- structural source: `tdlib`
- canonical schema: https://raw.githubusercontent.com/tdlib/td/refs/heads/master/td/generate/scheme/telegram_api.tl
- prose merge precedence: TDLib → Telegram Desktop → Core JSON
- source note: Canonical structure is the pinned TDLib telegram_api.tl; Layer 234 comes only from the matching Telegram Desktop end-of-file marker; core.telegram.org inputs enrich documentation and RPC error metadata without overriding structure.

## Source-diff notes

- tdlib_vs_core: changed_count=77; core_only_count=18; overlap_count=2338; tdlib_only_count=307
- tdlib_vs_tdesktop: changed_count=0; overlap_count=2634; tdesktop_only=null; tdlib_only=accessPointRule, bots.setBotSettings, help.configSimple, inputPeerPhotoFileLocationLegacy, inputStickerSetThumbLegacy, invokeWithApnsSecretPrefix, invokeWithBusinessConnectionPrefix, invokeWithGooglePlayIntegrityPrefix, invokeWithReCaptchaPrefix, ipPort, ipPortSecret
