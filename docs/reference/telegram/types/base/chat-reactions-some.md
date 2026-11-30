---
title: "chatReactionsSome"
description: "No description provided by the pinned schema."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "chatReactionsSome"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
schema_source: "tdlib"
constructor_id: "0x661d4037"
---

# `chatReactionsSome`

No description provided by the pinned schema.

## Signature

```tl
chatReactionsSome#661d4037 reactions:Vector<Reaction> = ChatReactions;
```

## Result type

`ChatReactions`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| reactions | Vector<Reaction> | — | — | No description provided by the pinned schema. |

## Python binding

```python
from miniproto.raw.types import ChatReactionsSome
```

Public access: `miniproto.raw.types.ChatReactionsSome`.

## Class reference

```python
from miniproto.raw.types import ChatReactionsSome

# Refer to the raw constructor class without constructing it or calling Telegram
constructor_type = ChatReactionsSome
```

## Result family

[`ChatReactions`](/reference/telegram/types/results/chat-reactions/)

## Relationships

- Result family: [`ChatReactions`](/reference/telegram/types/results/chat-reactions/)
- Related constructors: [`chatReactionsAll`](/reference/telegram/types/base/chat-reactions-all/), [`chatReactionsNone`](/reference/telegram/types/base/chat-reactions-none/)
- Accepted by: [`messages.setChatAvailableReactions`](/reference/telegram/functions/messages/set-chat-available-reactions/), [`channelAdminLogEventActionChangeAvailableReactions`](/reference/telegram/types/base/channel-admin-log-event-action-change-available-reactions/), [`channelFull`](/reference/telegram/types/base/channel-full/), [`chatFull`](/reference/telegram/types/base/chat-full/)

## Provenance

- structural source: `tdlib`
- canonical schema: https://raw.githubusercontent.com/tdlib/td/refs/heads/master/td/generate/scheme/telegram_api.tl
- prose merge precedence: TDLib → Telegram Desktop → Core JSON
- source note: Canonical structure is the pinned TDLib telegram_api.tl; Layer 234 comes only from the matching Telegram Desktop end-of-file marker; core.telegram.org inputs enrich documentation and RPC error metadata without overriding structure.

## Source-diff notes

- tdlib_vs_core: changed_count=77; core_only_count=18; overlap_count=2338; tdlib_only_count=307
- tdlib_vs_tdesktop: changed_count=0; overlap_count=2634; tdesktop_only=null; tdlib_only=accessPointRule, bots.setBotSettings, help.configSimple, inputPeerPhotoFileLocationLegacy, inputStickerSetThumbLegacy, invokeWithApnsSecretPrefix, invokeWithBusinessConnectionPrefix, invokeWithGooglePlayIntegrityPrefix, invokeWithReCaptchaPrefix, ipPort, ipPortSecret
