---
title: "messages.foundStickers"
description: "No description provided by the pinned schema."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "messages.foundStickers"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
schema_source: "tdlib"
constructor_id: "0x82c9e290"
---

# `messages.foundStickers`

No description provided by the pinned schema.

## Signature

```tl
messages.foundStickers#82c9e290 flags:# next_offset:flags.0?int hash:long stickers:Vector<Document> = messages.FoundStickers;
```

## Result type

`messages.FoundStickers`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — | No description provided by the pinned schema. |
| next_offset | flags.0?int | flags.0 | — | No description provided by the pinned schema. |
| hash | long | — | — | No description provided by the pinned schema. |
| stickers | Vector<Document> | — | — | No description provided by the pinned schema. |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| next_offset | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import MessagesFoundStickers
```

Public access: `miniproto.raw.types.MessagesFoundStickers`.

## Class reference

```python
from miniproto.raw.types import MessagesFoundStickers

# Refer to the raw constructor class without constructing it or calling Telegram
constructor_type = MessagesFoundStickers
```

## Result family

[`messages.FoundStickers`](/reference/telegram/types/results/messages-found-stickers/)

## Relationships

- Result family: [`messages.FoundStickers`](/reference/telegram/types/results/messages-found-stickers/)
- Related constructors: [`messages.foundStickersNotModified`](/reference/telegram/types/messages/found-stickers-not-modified/)
- Returned by: [`messages.searchStickers`](/reference/telegram/functions/messages/search-stickers/)

## Provenance

- structural source: `tdlib`
- canonical schema: https://raw.githubusercontent.com/tdlib/td/refs/heads/master/td/generate/scheme/telegram_api.tl
- prose merge precedence: TDLib → Telegram Desktop → Core JSON
- source note: Canonical structure is the pinned TDLib telegram_api.tl; Layer 234 comes only from the matching Telegram Desktop end-of-file marker; core.telegram.org inputs enrich documentation and RPC error metadata without overriding structure.

## Source-diff notes

- tdlib_vs_core: changed_count=77; core_only_count=18; overlap_count=2338; tdlib_only_count=307
- tdlib_vs_tdesktop: changed_count=0; overlap_count=2634; tdesktop_only=null; tdlib_only=accessPointRule, bots.setBotSettings, help.configSimple, inputPeerPhotoFileLocationLegacy, inputStickerSetThumbLegacy, invokeWithApnsSecretPrefix, invokeWithBusinessConnectionPrefix, invokeWithGooglePlayIntegrityPrefix, invokeWithReCaptchaPrefix, ipPort, ipPortSecret
