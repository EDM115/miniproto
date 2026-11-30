---
title: "messages.emojiGroups"
description: "No description provided by the pinned schema."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "messages.emojiGroups"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
schema_source: "tdlib"
constructor_id: "0x881fb94b"
---

# `messages.emojiGroups`

No description provided by the pinned schema.

## Signature

```tl
messages.emojiGroups#881fb94b hash:int groups:Vector<EmojiGroup> = messages.EmojiGroups;
```

## Result type

`messages.EmojiGroups`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| hash | int | — | — | No description provided by the pinned schema. |
| groups | Vector<EmojiGroup> | — | — | No description provided by the pinned schema. |

## Python binding

```python
from miniproto.raw.types import MessagesEmojiGroups
```

Public access: `miniproto.raw.types.MessagesEmojiGroups`.

## Class reference

```python
from miniproto.raw.types import MessagesEmojiGroups

# Refer to the raw constructor class without constructing it or calling Telegram
constructor_type = MessagesEmojiGroups
```

## Result family

[`messages.EmojiGroups`](/reference/telegram/types/results/messages-emoji-groups/)

## Relationships

- Result family: [`messages.EmojiGroups`](/reference/telegram/types/results/messages-emoji-groups/)
- Related constructors: [`messages.emojiGroupsNotModified`](/reference/telegram/types/messages/emoji-groups-not-modified/)
- Returned by: [`messages.getEmojiGroups`](/reference/telegram/functions/messages/get-emoji-groups/), [`messages.getEmojiProfilePhotoGroups`](/reference/telegram/functions/messages/get-emoji-profile-photo-groups/), [`messages.getEmojiStatusGroups`](/reference/telegram/functions/messages/get-emoji-status-groups/), [`messages.getEmojiStickerGroups`](/reference/telegram/functions/messages/get-emoji-sticker-groups/)

## Provenance

- structural source: `tdlib`
- canonical schema: https://raw.githubusercontent.com/tdlib/td/refs/heads/master/td/generate/scheme/telegram_api.tl
- prose merge precedence: TDLib → Telegram Desktop → Core JSON
- source note: Canonical structure is the pinned TDLib telegram_api.tl; Layer 234 comes only from the matching Telegram Desktop end-of-file marker; core.telegram.org inputs enrich documentation and RPC error metadata without overriding structure.

## Source-diff notes

- tdlib_vs_core: changed_count=77; core_only_count=18; overlap_count=2338; tdlib_only_count=307
- tdlib_vs_tdesktop: changed_count=0; overlap_count=2634; tdesktop_only=null; tdlib_only=accessPointRule, bots.setBotSettings, help.configSimple, inputPeerPhotoFileLocationLegacy, inputStickerSetThumbLegacy, invokeWithApnsSecretPrefix, invokeWithBusinessConnectionPrefix, invokeWithGooglePlayIntegrityPrefix, invokeWithReCaptchaPrefix, ipPort, ipPortSecret
