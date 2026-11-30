---
title: "shareThemeEmojiBackdrop"
description: "No description provided by the pinned schema."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "shareThemeEmojiBackdrop"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
schema_source: "tdlib"
constructor_id: "0x64b334e1"
---

# `shareThemeEmojiBackdrop`

No description provided by the pinned schema.

## Signature

```tl
shareThemeEmojiBackdrop#64b334e1 flags:# backdrop_id:flags.0?int emojis:flags.1?Vector<Reaction> = ShareTheme;
```

## Result type

`ShareTheme`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — | No description provided by the pinned schema. |
| backdrop_id | flags.0?int | flags.0 | — | No description provided by the pinned schema. |
| emojis | flags.1?Vector<Reaction> | flags.1 | — | No description provided by the pinned schema. |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| backdrop_id | 0 | Controlled by `flags`; present when this bit is set. |
| emojis | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import ShareThemeEmojiBackdrop
```

Public access: `miniproto.raw.types.ShareThemeEmojiBackdrop`.

## Class reference

```python
from miniproto.raw.types import ShareThemeEmojiBackdrop

# Refer to the raw constructor class without constructing it or calling Telegram
constructor_type = ShareThemeEmojiBackdrop
```

## Result family

[`ShareTheme`](/reference/telegram/types/results/share-theme/)

## Relationships

- Result family: [`ShareTheme`](/reference/telegram/types/results/share-theme/)
- Related constructors: [`inputShareThemeGift`](/reference/telegram/types/base/input-share-theme-gift/), [`shareThemeDefault`](/reference/telegram/types/base/share-theme-default/), [`shareThemeGift`](/reference/telegram/types/base/share-theme-gift/)
- Accepted by: [`messages.setShareTheme`](/reference/telegram/functions/messages/set-share-theme/), [`channelFull`](/reference/telegram/types/base/channel-full/), [`userFull`](/reference/telegram/types/base/user-full/)

## Provenance

- structural source: `tdlib`
- canonical schema: https://raw.githubusercontent.com/tdlib/td/refs/heads/master/td/generate/scheme/telegram_api.tl
- prose merge precedence: TDLib → Telegram Desktop → Core JSON
- source note: Canonical structure is the pinned TDLib telegram_api.tl; Layer 234 comes only from the matching Telegram Desktop end-of-file marker; core.telegram.org inputs enrich documentation and RPC error metadata without overriding structure.

## Source-diff notes

- tdlib_vs_core: changed_count=77; core_only_count=18; overlap_count=2338; tdlib_only_count=307
- tdlib_vs_tdesktop: changed_count=0; overlap_count=2634; tdesktop_only=null; tdlib_only=accessPointRule, bots.setBotSettings, help.configSimple, inputPeerPhotoFileLocationLegacy, inputStickerSetThumbLegacy, invokeWithApnsSecretPrefix, invokeWithBusinessConnectionPrefix, invokeWithGooglePlayIntegrityPrefix, invokeWithReCaptchaPrefix, ipPort, ipPortSecret
