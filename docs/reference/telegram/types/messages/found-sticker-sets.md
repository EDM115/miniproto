---
title: "messages.foundStickerSets"
description: "No description provided by the pinned schema."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "messages.foundStickerSets"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
schema_source: "tdlib"
constructor_id: "0x8af09dd2"
---

# `messages.foundStickerSets`

No description provided by the pinned schema.

## Signature

```tl
messages.foundStickerSets#8af09dd2 hash:long sets:Vector<StickerSetCovered> = messages.FoundStickerSets;
```

## Result type

`messages.FoundStickerSets`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| hash | long | — | — | No description provided by the pinned schema. |
| sets | Vector<StickerSetCovered> | — | — | No description provided by the pinned schema. |

## Python binding

```python
from miniproto.raw.types import MessagesFoundStickerSets
```

Public access: `miniproto.raw.types.MessagesFoundStickerSets`.

## Class reference

```python
from miniproto.raw.types import MessagesFoundStickerSets

# Refer to the raw constructor class without constructing it or calling Telegram
constructor_type = MessagesFoundStickerSets
```

## Result family

[`messages.FoundStickerSets`](/reference/telegram/types/results/messages-found-sticker-sets/)

## Relationships

- Result family: [`messages.FoundStickerSets`](/reference/telegram/types/results/messages-found-sticker-sets/)
- Related constructors: [`messages.foundStickerSetsNotModified`](/reference/telegram/types/messages/found-sticker-sets-not-modified/)
- Returned by: [`messages.searchEmojiStickerSets`](/reference/telegram/functions/messages/search-emoji-sticker-sets/), [`messages.searchStickerSets`](/reference/telegram/functions/messages/search-sticker-sets/)

## Provenance

- structural source: `tdlib`
- canonical schema: https://raw.githubusercontent.com/tdlib/td/refs/heads/master/td/generate/scheme/telegram_api.tl
- prose merge precedence: TDLib → Telegram Desktop → Core JSON
- source note: Canonical structure is the pinned TDLib telegram_api.tl; Layer 234 comes only from the matching Telegram Desktop end-of-file marker; core.telegram.org inputs enrich documentation and RPC error metadata without overriding structure.

## Source-diff notes

- tdlib_vs_core: changed_count=77; core_only_count=18; overlap_count=2338; tdlib_only_count=307
- tdlib_vs_tdesktop: changed_count=0; overlap_count=2634; tdesktop_only=null; tdlib_only=accessPointRule, bots.setBotSettings, help.configSimple, inputPeerPhotoFileLocationLegacy, inputStickerSetThumbLegacy, invokeWithApnsSecretPrefix, invokeWithBusinessConnectionPrefix, invokeWithGooglePlayIntegrityPrefix, invokeWithReCaptchaPrefix, ipPort, ipPortSecret
