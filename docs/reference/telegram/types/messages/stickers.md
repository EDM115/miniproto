---
title: "messages.stickers"
description: "No description provided by the pinned schema."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "messages.stickers"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
schema_source: "tdlib"
constructor_id: "0x30a6ec7e"
---

# `messages.stickers`

No description provided by the pinned schema.

## Signature

```tl
messages.stickers#30a6ec7e hash:long stickers:Vector<Document> = messages.Stickers;
```

## Result type

`messages.Stickers`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| hash | long | — | — | No description provided by the pinned schema. |
| stickers | Vector<Document> | — | — | No description provided by the pinned schema. |

## Python binding

```python
from miniproto.raw.types import MessagesStickers
```

Public access: `miniproto.raw.types.MessagesStickers`.

## Class reference

```python
from miniproto.raw.types import MessagesStickers

# Refer to the raw constructor class without constructing it or calling Telegram
constructor_type = MessagesStickers
```

## Result family

[`messages.Stickers`](/reference/telegram/types/results/messages-stickers/)

## Relationships

- Result family: [`messages.Stickers`](/reference/telegram/types/results/messages-stickers/)
- Related constructors: [`messages.stickersNotModified`](/reference/telegram/types/messages/stickers-not-modified/)
- Returned by: [`messages.getStickers`](/reference/telegram/functions/messages/get-stickers/)

## Provenance

- structural source: `tdlib`
- canonical schema: https://raw.githubusercontent.com/tdlib/td/refs/heads/master/td/generate/scheme/telegram_api.tl
- prose merge precedence: TDLib → Telegram Desktop → Core JSON
- source note: Canonical structure is the pinned TDLib telegram_api.tl; Layer 234 comes only from the matching Telegram Desktop end-of-file marker; core.telegram.org inputs enrich documentation and RPC error metadata without overriding structure.

## Source-diff notes

- tdlib_vs_core: changed_count=77; core_only_count=18; overlap_count=2338; tdlib_only_count=307
- tdlib_vs_tdesktop: changed_count=0; overlap_count=2634; tdesktop_only=null; tdlib_only=accessPointRule, bots.setBotSettings, help.configSimple, inputPeerPhotoFileLocationLegacy, inputStickerSetThumbLegacy, invokeWithApnsSecretPrefix, invokeWithBusinessConnectionPrefix, invokeWithGooglePlayIntegrityPrefix, invokeWithReCaptchaPrefix, ipPort, ipPortSecret
