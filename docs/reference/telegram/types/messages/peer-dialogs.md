---
title: "messages.peerDialogs"
description: "No description provided by the pinned schema."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "messages.peerDialogs"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
schema_source: "tdlib"
constructor_id: "0xa749f3e5"
---

# `messages.peerDialogs`

No description provided by the pinned schema.

## Signature

```tl
messages.peerDialogs#a749f3e5 flags:# topics:flags.0?Vector<ForumTopic> dialogs:Vector<Dialog> messages:Vector<Message> chats:Vector<Chat> users:Vector<User> state:updates.State = messages.PeerDialogs;
```

## Result type

`messages.PeerDialogs`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — | No description provided by the pinned schema. |
| topics | flags.0?Vector<ForumTopic> | flags.0 | — | No description provided by the pinned schema. |
| dialogs | Vector<Dialog> | — | — | No description provided by the pinned schema. |
| messages | Vector<Message> | — | — | No description provided by the pinned schema. |
| chats | Vector<Chat> | — | — | No description provided by the pinned schema. |
| users | Vector<User> | — | — | No description provided by the pinned schema. |
| state | updates.State | — | — | No description provided by the pinned schema. |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| topics | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import MessagesPeerDialogs
```

Public access: `miniproto.raw.types.MessagesPeerDialogs`.

## Class reference

```python
from miniproto.raw.types import MessagesPeerDialogs

# Refer to the raw constructor class without constructing it or calling Telegram
constructor_type = MessagesPeerDialogs
```

## Result family

[`messages.PeerDialogs`](/reference/telegram/types/results/messages-peer-dialogs/)

## Relationships

- Result family: [`messages.PeerDialogs`](/reference/telegram/types/results/messages-peer-dialogs/)
- Returned by: [`messages.getPeerDialogs`](/reference/telegram/functions/messages/get-peer-dialogs/), [`messages.getPinnedDialogs`](/reference/telegram/functions/messages/get-pinned-dialogs/)

## Provenance

- structural source: `tdlib`
- canonical schema: https://raw.githubusercontent.com/tdlib/td/refs/heads/master/td/generate/scheme/telegram_api.tl
- prose merge precedence: TDLib → Telegram Desktop → Core JSON
- source note: Canonical structure is the pinned TDLib telegram_api.tl; Layer 234 comes only from the matching Telegram Desktop end-of-file marker; core.telegram.org inputs enrich documentation and RPC error metadata without overriding structure.

## Source-diff notes

- tdlib_vs_core: changed_count=77; core_only_count=18; overlap_count=2338; tdlib_only_count=307
- tdlib_vs_tdesktop: changed_count=0; overlap_count=2634; tdesktop_only=null; tdlib_only=accessPointRule, bots.setBotSettings, help.configSimple, inputPeerPhotoFileLocationLegacy, inputStickerSetThumbLegacy, invokeWithApnsSecretPrefix, invokeWithBusinessConnectionPrefix, invokeWithGooglePlayIntegrityPrefix, invokeWithReCaptchaPrefix, ipPort, ipPortSecret
