---
title: "storyAlbum"
description: "No description provided by the pinned schema."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "storyAlbum"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
schema_source: "tdlib"
constructor_id: "0x9325705a"
---

# `storyAlbum`

No description provided by the pinned schema.

## Signature

```tl
storyAlbum#9325705a flags:# album_id:int title:string icon_photo:flags.0?Photo icon_video:flags.1?Document = StoryAlbum;
```

## Result type

`StoryAlbum`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — | No description provided by the pinned schema. |
| album_id | int | — | — | No description provided by the pinned schema. |
| title | string | — | — | No description provided by the pinned schema. |
| icon_photo | flags.0?Photo | flags.0 | — | No description provided by the pinned schema. |
| icon_video | flags.1?Document | flags.1 | — | No description provided by the pinned schema. |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| icon_photo | 0 | Controlled by `flags`; present when this bit is set. |
| icon_video | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import StoryAlbum
```

Public access: `miniproto.raw.types.StoryAlbum`.

## Class reference

```python
from miniproto.raw.types import StoryAlbum

# Refer to the raw constructor class without constructing it or calling Telegram
constructor_type = StoryAlbum
```

## Result family

[`StoryAlbum`](/reference/telegram/types/results/story-album/)

## Relationships

- Result family: [`StoryAlbum`](/reference/telegram/types/results/story-album/)
- Accepted by: [`stories.albums`](/reference/telegram/types/stories/albums/)
- Returned by: [`stories.createAlbum`](/reference/telegram/functions/stories/create-album/), [`stories.updateAlbum`](/reference/telegram/functions/stories/update-album/)

## Provenance

- structural source: `tdlib`
- canonical schema: https://raw.githubusercontent.com/tdlib/td/refs/heads/master/td/generate/scheme/telegram_api.tl
- prose merge precedence: TDLib → Telegram Desktop → Core JSON
- source note: Canonical structure is the pinned TDLib telegram_api.tl; Layer 234 comes only from the matching Telegram Desktop end-of-file marker; core.telegram.org inputs enrich documentation and RPC error metadata without overriding structure.

## Source-diff notes

- tdlib_vs_core: changed_count=77; core_only_count=18; overlap_count=2338; tdlib_only_count=307
- tdlib_vs_tdesktop: changed_count=0; overlap_count=2634; tdesktop_only=null; tdlib_only=accessPointRule, bots.setBotSettings, help.configSimple, inputPeerPhotoFileLocationLegacy, inputStickerSetThumbLegacy, invokeWithApnsSecretPrefix, invokeWithBusinessConnectionPrefix, invokeWithGooglePlayIntegrityPrefix, invokeWithReCaptchaPrefix, ipPort, ipPortSecret
