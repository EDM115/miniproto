---
title: "stories.albums"
description: "No description provided by the pinned schema."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "stories.albums"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "stories"
schema_source: "tdlib"
constructor_id: "0xc3987a3a"
---

# `stories.albums`

No description provided by the pinned schema.

## Signature

```tl
stories.albums#c3987a3a hash:long albums:Vector<StoryAlbum> = stories.Albums;
```

## Result type

`stories.Albums`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| hash | long | — | — | No description provided by the pinned schema. |
| albums | Vector<StoryAlbum> | — | — | No description provided by the pinned schema. |

## Python binding

```python
from miniproto.raw.types import StoriesAlbums
```

Public access: `miniproto.raw.types.StoriesAlbums`.

## Class reference

```python
from miniproto.raw.types import StoriesAlbums

# Refer to the raw constructor class without constructing it or calling Telegram
constructor_type = StoriesAlbums
```

## Result family

[`stories.Albums`](/reference/telegram/types/results/stories-albums/)

## Relationships

- Result family: [`stories.Albums`](/reference/telegram/types/results/stories-albums/)
- Related constructors: [`stories.albumsNotModified`](/reference/telegram/types/stories/albums-not-modified/)
- Returned by: [`stories.getAlbums`](/reference/telegram/functions/stories/get-albums/)

## Provenance

- structural source: `tdlib`
- canonical schema: https://raw.githubusercontent.com/tdlib/td/refs/heads/master/td/generate/scheme/telegram_api.tl
- prose merge precedence: TDLib → Telegram Desktop → Core JSON
- source note: Canonical structure is the pinned TDLib telegram_api.tl; Layer 234 comes only from the matching Telegram Desktop end-of-file marker; core.telegram.org inputs enrich documentation and RPC error metadata without overriding structure.

## Source-diff notes

- tdlib_vs_core: changed_count=77; core_only_count=18; overlap_count=2338; tdlib_only_count=307
- tdlib_vs_tdesktop: changed_count=0; overlap_count=2634; tdesktop_only=null; tdlib_only=accessPointRule, bots.setBotSettings, help.configSimple, inputPeerPhotoFileLocationLegacy, inputStickerSetThumbLegacy, invokeWithApnsSecretPrefix, invokeWithBusinessConnectionPrefix, invokeWithGooglePlayIntegrityPrefix, invokeWithReCaptchaPrefix, ipPort, ipPortSecret
