---
title: "messages.quickReplies"
description: "No description provided by the pinned schema."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "messages.quickReplies"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
schema_source: "tdlib"
constructor_id: "0xc68d6695"
---

# `messages.quickReplies`

No description provided by the pinned schema.

## Signature

```tl
messages.quickReplies#c68d6695 quick_replies:Vector<QuickReply> messages:Vector<Message> chats:Vector<Chat> users:Vector<User> = messages.QuickReplies;
```

## Result type

`messages.QuickReplies`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| quick_replies | Vector<QuickReply> | — | — | No description provided by the pinned schema. |
| messages | Vector<Message> | — | — | No description provided by the pinned schema. |
| chats | Vector<Chat> | — | — | No description provided by the pinned schema. |
| users | Vector<User> | — | — | No description provided by the pinned schema. |

## Python binding

```python
from miniproto.raw.types import MessagesQuickReplies
```

Public access: `miniproto.raw.types.MessagesQuickReplies`.

## Class reference

```python
from miniproto.raw.types import MessagesQuickReplies

# Refer to the raw constructor class without constructing it or calling Telegram
constructor_type = MessagesQuickReplies
```

## Result family

[`messages.QuickReplies`](/reference/telegram/types/results/messages-quick-replies/)

## Relationships

- Result family: [`messages.QuickReplies`](/reference/telegram/types/results/messages-quick-replies/)
- Related constructors: [`messages.quickRepliesNotModified`](/reference/telegram/types/messages/quick-replies-not-modified/)
- Returned by: [`messages.getQuickReplies`](/reference/telegram/functions/messages/get-quick-replies/)

## Provenance

- structural source: `tdlib`
- canonical schema: https://raw.githubusercontent.com/tdlib/td/refs/heads/master/td/generate/scheme/telegram_api.tl
- prose merge precedence: TDLib → Telegram Desktop → Core JSON
- source note: Canonical structure is the pinned TDLib telegram_api.tl; Layer 234 comes only from the matching Telegram Desktop end-of-file marker; core.telegram.org inputs enrich documentation and RPC error metadata without overriding structure.

## Source-diff notes

- tdlib_vs_core: changed_count=77; core_only_count=18; overlap_count=2338; tdlib_only_count=307
- tdlib_vs_tdesktop: changed_count=0; overlap_count=2634; tdesktop_only=null; tdlib_only=accessPointRule, bots.setBotSettings, help.configSimple, inputPeerPhotoFileLocationLegacy, inputStickerSetThumbLegacy, invokeWithApnsSecretPrefix, invokeWithBusinessConnectionPrefix, invokeWithGooglePlayIntegrityPrefix, invokeWithReCaptchaPrefix, ipPort, ipPortSecret
