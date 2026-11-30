---
title: "storiesStealthMode"
description: "No description provided by the pinned schema."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "storiesStealthMode"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
schema_source: "tdlib"
constructor_id: "0x712e27fd"
---

# `storiesStealthMode`

No description provided by the pinned schema.

## Signature

```tl
storiesStealthMode#712e27fd flags:# active_until_date:flags.0?int cooldown_until_date:flags.1?int = StoriesStealthMode;
```

## Result type

`StoriesStealthMode`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — | No description provided by the pinned schema. |
| active_until_date | flags.0?int | flags.0 | — | No description provided by the pinned schema. |
| cooldown_until_date | flags.1?int | flags.1 | — | No description provided by the pinned schema. |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| active_until_date | 0 | Controlled by `flags`; present when this bit is set. |
| cooldown_until_date | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import StoriesStealthMode
```

Public access: `miniproto.raw.types.StoriesStealthMode`.

## Class reference

```python
from miniproto.raw.types import StoriesStealthMode

# Refer to the raw constructor class without constructing it or calling Telegram
constructor_type = StoriesStealthMode
```

## Result family

[`StoriesStealthMode`](/reference/telegram/types/results/stories-stealth-mode/)

## Relationships

- Result family: [`StoriesStealthMode`](/reference/telegram/types/results/stories-stealth-mode/)
- Accepted by: [`stories.allStories`](/reference/telegram/types/stories/all-stories/), [`stories.allStoriesNotModified`](/reference/telegram/types/stories/all-stories-not-modified/), [`updateStoriesStealthMode`](/reference/telegram/types/base/update-stories-stealth-mode/)

## Provenance

- structural source: `tdlib`
- canonical schema: https://raw.githubusercontent.com/tdlib/td/refs/heads/master/td/generate/scheme/telegram_api.tl
- prose merge precedence: TDLib → Telegram Desktop → Core JSON
- source note: Canonical structure is the pinned TDLib telegram_api.tl; Layer 234 comes only from the matching Telegram Desktop end-of-file marker; core.telegram.org inputs enrich documentation and RPC error metadata without overriding structure.

## Source-diff notes

- tdlib_vs_core: changed_count=77; core_only_count=18; overlap_count=2338; tdlib_only_count=307
- tdlib_vs_tdesktop: changed_count=0; overlap_count=2634; tdesktop_only=null; tdlib_only=accessPointRule, bots.setBotSettings, help.configSimple, inputPeerPhotoFileLocationLegacy, inputStickerSetThumbLegacy, invokeWithApnsSecretPrefix, invokeWithBusinessConnectionPrefix, invokeWithGooglePlayIntegrityPrefix, invokeWithReCaptchaPrefix, ipPort, ipPortSecret
