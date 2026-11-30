---
title: "inputShareThemeGift"
description: "No description provided by the pinned schema."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "inputShareThemeGift"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
schema_source: "tdlib"
constructor_id: "0x3fb92b5b"
---

# `inputShareThemeGift`

No description provided by the pinned schema.

## Signature

```tl
inputShareThemeGift#3fb92b5b stargift:InputSavedStarGift = ShareTheme;
```

## Result type

`ShareTheme`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| stargift | InputSavedStarGift | — | — | No description provided by the pinned schema. |

## Python binding

```python
from miniproto.raw.types import InputShareThemeGift
```

Public access: `miniproto.raw.types.InputShareThemeGift`.

## Class reference

```python
from miniproto.raw.types import InputShareThemeGift

# Refer to the raw constructor class without constructing it or calling Telegram
constructor_type = InputShareThemeGift
```

## Result family

[`ShareTheme`](/reference/telegram/types/results/share-theme/)

## Relationships

- Result family: [`ShareTheme`](/reference/telegram/types/results/share-theme/)
- Related constructors: [`shareThemeDefault`](/reference/telegram/types/base/share-theme-default/), [`shareThemeEmojiBackdrop`](/reference/telegram/types/base/share-theme-emoji-backdrop/), [`shareThemeGift`](/reference/telegram/types/base/share-theme-gift/)
- Accepted by: [`messages.setShareTheme`](/reference/telegram/functions/messages/set-share-theme/), [`channelFull`](/reference/telegram/types/base/channel-full/), [`userFull`](/reference/telegram/types/base/user-full/)

## Provenance

- structural source: `tdlib`
- canonical schema: https://raw.githubusercontent.com/tdlib/td/refs/heads/master/td/generate/scheme/telegram_api.tl
- prose merge precedence: TDLib → Telegram Desktop → Core JSON
- source note: Canonical structure is the pinned TDLib telegram_api.tl; Layer 234 comes only from the matching Telegram Desktop end-of-file marker; core.telegram.org inputs enrich documentation and RPC error metadata without overriding structure.

## Source-diff notes

- tdlib_vs_core: changed_count=77; core_only_count=18; overlap_count=2338; tdlib_only_count=307
- tdlib_vs_tdesktop: changed_count=0; overlap_count=2634; tdesktop_only=null; tdlib_only=accessPointRule, bots.setBotSettings, help.configSimple, inputPeerPhotoFileLocationLegacy, inputStickerSetThumbLegacy, invokeWithApnsSecretPrefix, invokeWithBusinessConnectionPrefix, invokeWithGooglePlayIntegrityPrefix, invokeWithReCaptchaPrefix, ipPort, ipPortSecret
