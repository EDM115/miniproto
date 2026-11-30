---
title: "postInteractionCountersStory"
description: "No description provided by the pinned schema."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "postInteractionCountersStory"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
schema_source: "tdlib"
constructor_id: "0x8a480e27"
---

# `postInteractionCountersStory`

No description provided by the pinned schema.

## Signature

```tl
postInteractionCountersStory#8a480e27 story_id:int views:int forwards:int reactions:int = PostInteractionCounters;
```

## Result type

`PostInteractionCounters`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| story_id | int | — | — | No description provided by the pinned schema. |
| views | int | — | — | No description provided by the pinned schema. |
| forwards | int | — | — | No description provided by the pinned schema. |
| reactions | int | — | — | No description provided by the pinned schema. |

## Python binding

```python
from miniproto.raw.types import PostInteractionCountersStory
```

Public access: `miniproto.raw.types.PostInteractionCountersStory`.

## Class reference

```python
from miniproto.raw.types import PostInteractionCountersStory

# Refer to the raw constructor class without constructing it or calling Telegram
constructor_type = PostInteractionCountersStory
```

## Result family

[`PostInteractionCounters`](/reference/telegram/types/results/post-interaction-counters/)

## Relationships

- Result family: [`PostInteractionCounters`](/reference/telegram/types/results/post-interaction-counters/)
- Related constructors: [`postInteractionCountersMessage`](/reference/telegram/types/base/post-interaction-counters-message/)
- Accepted by: [`stats.broadcastStats`](/reference/telegram/types/stats/broadcast-stats/)

## Provenance

- structural source: `tdlib`
- canonical schema: https://raw.githubusercontent.com/tdlib/td/refs/heads/master/td/generate/scheme/telegram_api.tl
- prose merge precedence: TDLib → Telegram Desktop → Core JSON
- source note: Canonical structure is the pinned TDLib telegram_api.tl; Layer 234 comes only from the matching Telegram Desktop end-of-file marker; core.telegram.org inputs enrich documentation and RPC error metadata without overriding structure.

## Source-diff notes

- tdlib_vs_core: changed_count=77; core_only_count=18; overlap_count=2338; tdlib_only_count=307
- tdlib_vs_tdesktop: changed_count=0; overlap_count=2634; tdesktop_only=null; tdlib_only=accessPointRule, bots.setBotSettings, help.configSimple, inputPeerPhotoFileLocationLegacy, inputStickerSetThumbLegacy, invokeWithApnsSecretPrefix, invokeWithBusinessConnectionPrefix, invokeWithGooglePlayIntegrityPrefix, invokeWithReCaptchaPrefix, ipPort, ipPortSecret
