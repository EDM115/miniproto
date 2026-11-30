---
title: "storyItemSkipped"
description: "No description provided by the pinned schema."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "storyItemSkipped"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
schema_source: "tdlib"
constructor_id: "0xffadc913"
---

# `storyItemSkipped`

No description provided by the pinned schema.

## Signature

```tl
storyItemSkipped#ffadc913 flags:# close_friends:flags.8?true live:flags.9?true id:int date:int expire_date:int = StoryItem;
```

## Result type

`StoryItem`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — | No description provided by the pinned schema. |
| close_friends | flags.8?true | flags.8 | — | No description provided by the pinned schema. |
| live | flags.9?true | flags.9 | — | No description provided by the pinned schema. |
| id | int | — | — | No description provided by the pinned schema. |
| date | int | — | — | No description provided by the pinned schema. |
| expire_date | int | — | — | No description provided by the pinned schema. |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| close_friends | 8 | Controlled by `flags`; present when this bit is set. |
| live | 9 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import StoryItemSkipped
```

Public access: `miniproto.raw.types.StoryItemSkipped`.

## Class reference

```python
from miniproto.raw.types import StoryItemSkipped

# Refer to the raw constructor class without constructing it or calling Telegram
constructor_type = StoryItemSkipped
```

## Result family

[`StoryItem`](/reference/telegram/types/results/story-item/)

## Relationships

- Result family: [`StoryItem`](/reference/telegram/types/results/story-item/)
- Related constructors: [`storyItem`](/reference/telegram/types/base/story-item/), [`storyItemDeleted`](/reference/telegram/types/base/story-item-deleted/)
- Accepted by: [`foundStory`](/reference/telegram/types/base/found-story/), [`messageMediaStory`](/reference/telegram/types/base/message-media-story/), [`peerStories`](/reference/telegram/types/base/peer-stories/), [`publicForwardStory`](/reference/telegram/types/base/public-forward-story/), [`stories.stories`](/reference/telegram/types/stories/stories/), [`storyReactionPublicRepost`](/reference/telegram/types/base/story-reaction-public-repost/), [`storyViewPublicRepost`](/reference/telegram/types/base/story-view-public-repost/), [`updateStory`](/reference/telegram/types/base/update-story/), [`webPageAttributeStory`](/reference/telegram/types/base/web-page-attribute-story/)

## Provenance

- structural source: `tdlib`
- canonical schema: https://raw.githubusercontent.com/tdlib/td/refs/heads/master/td/generate/scheme/telegram_api.tl
- prose merge precedence: TDLib → Telegram Desktop → Core JSON
- source note: Canonical structure is the pinned TDLib telegram_api.tl; Layer 234 comes only from the matching Telegram Desktop end-of-file marker; core.telegram.org inputs enrich documentation and RPC error metadata without overriding structure.

## Source-diff notes

- tdlib_vs_core: changed_count=77; core_only_count=18; overlap_count=2338; tdlib_only_count=307
- tdlib_vs_tdesktop: changed_count=0; overlap_count=2634; tdesktop_only=null; tdlib_only=accessPointRule, bots.setBotSettings, help.configSimple, inputPeerPhotoFileLocationLegacy, inputStickerSetThumbLegacy, invokeWithApnsSecretPrefix, invokeWithBusinessConnectionPrefix, invokeWithGooglePlayIntegrityPrefix, invokeWithReCaptchaPrefix, ipPort, ipPortSecret
