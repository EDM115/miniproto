---
title: "storyReactionPublicRepost"
description: "No description provided by the pinned schema."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "storyReactionPublicRepost"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
schema_source: "tdlib"
constructor_id: "0xcfcd0f13"
---

# `storyReactionPublicRepost`

No description provided by the pinned schema.

## Signature

```tl
storyReactionPublicRepost#cfcd0f13 peer_id:Peer story:StoryItem = StoryReaction;
```

## Result type

`StoryReaction`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| peer_id | Peer | — | — | No description provided by the pinned schema. |
| story | StoryItem | — | — | No description provided by the pinned schema. |

## Python binding

```python
from miniproto.raw.types import StoryReactionPublicRepost
```

Public access: `miniproto.raw.types.StoryReactionPublicRepost`.

## Class reference

```python
from miniproto.raw.types import StoryReactionPublicRepost

# Refer to the raw constructor class without constructing it or calling Telegram
constructor_type = StoryReactionPublicRepost
```

## Result family

[`StoryReaction`](/reference/telegram/types/results/story-reaction/)

## Relationships

- Result family: [`StoryReaction`](/reference/telegram/types/results/story-reaction/)
- Related constructors: [`storyReaction`](/reference/telegram/types/base/story-reaction/), [`storyReactionPublicForward`](/reference/telegram/types/base/story-reaction-public-forward/)
- Accepted by: [`stories.storyReactionsList`](/reference/telegram/types/stories/story-reactions-list/)

## Provenance

- structural source: `tdlib`
- canonical schema: https://raw.githubusercontent.com/tdlib/td/refs/heads/master/td/generate/scheme/telegram_api.tl
- prose merge precedence: TDLib → Telegram Desktop → Core JSON
- source note: Canonical structure is the pinned TDLib telegram_api.tl; Layer 234 comes only from the matching Telegram Desktop end-of-file marker; core.telegram.org inputs enrich documentation and RPC error metadata without overriding structure.

## Source-diff notes

- tdlib_vs_core: changed_count=77; core_only_count=18; overlap_count=2338; tdlib_only_count=307
- tdlib_vs_tdesktop: changed_count=0; overlap_count=2634; tdesktop_only=null; tdlib_only=accessPointRule, bots.setBotSettings, help.configSimple, inputPeerPhotoFileLocationLegacy, inputStickerSetThumbLegacy, invokeWithApnsSecretPrefix, invokeWithBusinessConnectionPrefix, invokeWithGooglePlayIntegrityPrefix, invokeWithReCaptchaPrefix, ipPort, ipPortSecret
