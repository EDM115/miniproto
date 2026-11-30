---
title: "peerStories"
description: "No description provided by the pinned schema."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "peerStories"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
schema_source: "tdlib"
constructor_id: "0x9a35e999"
---

# `peerStories`

No description provided by the pinned schema.

## Signature

```tl
peerStories#9a35e999 flags:# peer:Peer max_read_id:flags.0?int stories:Vector<StoryItem> = PeerStories;
```

## Result type

`PeerStories`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — | No description provided by the pinned schema. |
| peer | Peer | — | — | No description provided by the pinned schema. |
| max_read_id | flags.0?int | flags.0 | — | No description provided by the pinned schema. |
| stories | Vector<StoryItem> | — | — | No description provided by the pinned schema. |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| max_read_id | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import PeerStories
```

Public access: `miniproto.raw.types.PeerStories`.

## Class reference

```python
from miniproto.raw.types import PeerStories

# Refer to the raw constructor class without constructing it or calling Telegram
constructor_type = PeerStories
```

## Result family

[`PeerStories`](/reference/telegram/types/results/peer-stories/)

## Relationships

- Result family: [`PeerStories`](/reference/telegram/types/results/peer-stories/)
- Accepted by: [`channelFull`](/reference/telegram/types/base/channel-full/), [`stories.allStories`](/reference/telegram/types/stories/all-stories/), [`stories.peerStories`](/reference/telegram/types/stories/peer-stories/), [`userFull`](/reference/telegram/types/base/user-full/)

## Provenance

- structural source: `tdlib`
- canonical schema: https://raw.githubusercontent.com/tdlib/td/refs/heads/master/td/generate/scheme/telegram_api.tl
- prose merge precedence: TDLib → Telegram Desktop → Core JSON
- source note: Canonical structure is the pinned TDLib telegram_api.tl; Layer 234 comes only from the matching Telegram Desktop end-of-file marker; core.telegram.org inputs enrich documentation and RPC error metadata without overriding structure.

## Source-diff notes

- tdlib_vs_core: changed_count=77; core_only_count=18; overlap_count=2338; tdlib_only_count=307
- tdlib_vs_tdesktop: changed_count=0; overlap_count=2634; tdesktop_only=null; tdlib_only=accessPointRule, bots.setBotSettings, help.configSimple, inputPeerPhotoFileLocationLegacy, inputStickerSetThumbLegacy, invokeWithApnsSecretPrefix, invokeWithBusinessConnectionPrefix, invokeWithGooglePlayIntegrityPrefix, invokeWithReCaptchaPrefix, ipPort, ipPortSecret
