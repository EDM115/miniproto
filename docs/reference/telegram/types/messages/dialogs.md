---
title: "messages.dialogs"
description: "No description provided by the pinned schema."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "messages.dialogs"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
schema_source: "tdlib"
constructor_id: "0x2dfdd993"
---

# `messages.dialogs`

No description provided by the pinned schema.

## Signature

```tl
messages.dialogs#2dfdd993 flags:# topics:flags.0?Vector<ForumTopic> dialogs:Vector<Dialog> messages:Vector<Message> chats:Vector<Chat> users:Vector<User> = messages.Dialogs;
```

## Result type

`messages.Dialogs`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — | No description provided by the pinned schema. |
| topics | flags.0?Vector<ForumTopic> | flags.0 | — | No description provided by the pinned schema. |
| dialogs | Vector<Dialog> | — | — | No description provided by the pinned schema. |
| messages | Vector<Message> | — | — | No description provided by the pinned schema. |
| chats | Vector<Chat> | — | — | No description provided by the pinned schema. |
| users | Vector<User> | — | — | No description provided by the pinned schema. |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| topics | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import MessagesDialogs
```

Public access: `miniproto.raw.types.MessagesDialogs`.

## Class reference

```python
from miniproto.raw.types import MessagesDialogs

# Refer to the raw constructor class without constructing it or calling Telegram
constructor_type = MessagesDialogs
```

## Result family

[`messages.Dialogs`](/reference/telegram/types/results/messages-dialogs/)

## Relationships

- Result family: [`messages.Dialogs`](/reference/telegram/types/results/messages-dialogs/)
- Related constructors: [`messages.dialogsNotModified`](/reference/telegram/types/messages/dialogs-not-modified/), [`messages.dialogsSlice`](/reference/telegram/types/messages/dialogs-slice/)
- Returned by: [`messages.getDialogs`](/reference/telegram/functions/messages/get-dialogs/)

## Provenance

- structural source: `tdlib`
- canonical schema: https://raw.githubusercontent.com/tdlib/td/refs/heads/master/td/generate/scheme/telegram_api.tl
- prose merge precedence: TDLib → Telegram Desktop → Core JSON
- source note: Canonical structure is the pinned TDLib telegram_api.tl; Layer 234 comes only from the matching Telegram Desktop end-of-file marker; core.telegram.org inputs enrich documentation and RPC error metadata without overriding structure.

## Source-diff notes

- tdlib_vs_core: changed_count=77; core_only_count=18; overlap_count=2338; tdlib_only_count=307
- tdlib_vs_tdesktop: changed_count=0; overlap_count=2634; tdesktop_only=null; tdlib_only=accessPointRule, bots.setBotSettings, help.configSimple, inputPeerPhotoFileLocationLegacy, inputStickerSetThumbLegacy, invokeWithApnsSecretPrefix, invokeWithBusinessConnectionPrefix, invokeWithGooglePlayIntegrityPrefix, invokeWithReCaptchaPrefix, ipPort, ipPortSecret
