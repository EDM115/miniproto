---
title: "inputMessageCallbackQuery"
description: "No description provided by the pinned schema."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "inputMessageCallbackQuery"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
schema_source: "tdlib"
constructor_id: "0xacfa1a7e"
---

# `inputMessageCallbackQuery`

No description provided by the pinned schema.

## Signature

```tl
inputMessageCallbackQuery#acfa1a7e id:int query_id:long = InputMessage;
```

## Result type

`InputMessage`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| id | int | — | — | No description provided by the pinned schema. |
| query_id | long | — | — | No description provided by the pinned schema. |

## Python binding

```python
from miniproto.raw.types import InputMessageCallbackQuery
```

Public access: `miniproto.raw.types.InputMessageCallbackQuery`.

## Class reference

```python
from miniproto.raw.types import InputMessageCallbackQuery

# Refer to the raw constructor class without constructing it or calling Telegram
constructor_type = InputMessageCallbackQuery
```

## Result family

[`InputMessage`](/reference/telegram/types/results/input-message/)

## Relationships

- Result family: [`InputMessage`](/reference/telegram/types/results/input-message/)
- Related constructors: [`inputMessageID`](/reference/telegram/types/base/input-message-id/), [`inputMessagePinned`](/reference/telegram/types/base/input-message-pinned/), [`inputMessageReplyTo`](/reference/telegram/types/base/input-message-reply-to/)
- Accepted by: [`channels.getMessages`](/reference/telegram/functions/channels/get-messages/), [`messages.getMessages`](/reference/telegram/functions/messages/get-messages/)

## Provenance

- structural source: `tdlib`
- canonical schema: https://raw.githubusercontent.com/tdlib/td/refs/heads/master/td/generate/scheme/telegram_api.tl
- prose merge precedence: TDLib → Telegram Desktop → Core JSON
- source note: Canonical structure is the pinned TDLib telegram_api.tl; Layer 234 comes only from the matching Telegram Desktop end-of-file marker; core.telegram.org inputs enrich documentation and RPC error metadata without overriding structure.

## Source-diff notes

- tdlib_vs_core: changed_count=77; core_only_count=18; overlap_count=2338; tdlib_only_count=307
- tdlib_vs_tdesktop: changed_count=0; overlap_count=2634; tdesktop_only=null; tdlib_only=accessPointRule, bots.setBotSettings, help.configSimple, inputPeerPhotoFileLocationLegacy, inputStickerSetThumbLegacy, invokeWithApnsSecretPrefix, invokeWithBusinessConnectionPrefix, invokeWithGooglePlayIntegrityPrefix, invokeWithReCaptchaPrefix, ipPort, ipPortSecret
