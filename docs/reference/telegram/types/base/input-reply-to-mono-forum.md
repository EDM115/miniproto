---
title: "inputReplyToMonoForum"
description: "No description provided by the pinned schema."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "inputReplyToMonoForum"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
schema_source: "tdlib"
constructor_id: "0x69d66c45"
---

# `inputReplyToMonoForum`

No description provided by the pinned schema.

## Signature

```tl
inputReplyToMonoForum#69d66c45 monoforum_peer_id:InputPeer = InputReplyTo;
```

## Result type

`InputReplyTo`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| monoforum_peer_id | InputPeer | — | — | No description provided by the pinned schema. |

## Python binding

```python
from miniproto.raw.types import InputReplyToMonoForum
```

Public access: `miniproto.raw.types.InputReplyToMonoForum`.

## Class reference

```python
from miniproto.raw.types import InputReplyToMonoForum

# Refer to the raw constructor class without constructing it or calling Telegram
constructor_type = InputReplyToMonoForum
```

## Result family

[`InputReplyTo`](/reference/telegram/types/results/input-reply-to/)

## Relationships

- Result family: [`InputReplyTo`](/reference/telegram/types/results/input-reply-to/)
- Related constructors: [`inputReplyToEphemeralMessage`](/reference/telegram/types/base/input-reply-to-ephemeral-message/), [`inputReplyToMessage`](/reference/telegram/types/base/input-reply-to-message/), [`inputReplyToStory`](/reference/telegram/types/base/input-reply-to-story/)
- Accepted by: [`ephemeral.sendMessage`](/reference/telegram/functions/ephemeral/send-message/), [`messages.forwardMessages`](/reference/telegram/functions/messages/forward-messages/), [`messages.prolongWebView`](/reference/telegram/functions/messages/prolong-web-view/), [`messages.requestWebView`](/reference/telegram/functions/messages/request-web-view/), [`messages.saveDraft`](/reference/telegram/functions/messages/save-draft/), [`messages.sendInlineBotResult`](/reference/telegram/functions/messages/send-inline-bot-result/), [`messages.sendMedia`](/reference/telegram/functions/messages/send-media/), [`messages.sendMessage`](/reference/telegram/functions/messages/send-message/), [`messages.sendMultiMedia`](/reference/telegram/functions/messages/send-multi-media/), [`messages.sendScreenshotNotification`](/reference/telegram/functions/messages/send-screenshot-notification/), [`draftMessage`](/reference/telegram/types/base/draft-message/)

## Provenance

- structural source: `tdlib`
- canonical schema: https://raw.githubusercontent.com/tdlib/td/refs/heads/master/td/generate/scheme/telegram_api.tl
- prose merge precedence: TDLib → Telegram Desktop → Core JSON
- source note: Canonical structure is the pinned TDLib telegram_api.tl; Layer 234 comes only from the matching Telegram Desktop end-of-file marker; core.telegram.org inputs enrich documentation and RPC error metadata without overriding structure.

## Source-diff notes

- tdlib_vs_core: changed_count=77; core_only_count=18; overlap_count=2338; tdlib_only_count=307
- tdlib_vs_tdesktop: changed_count=0; overlap_count=2634; tdesktop_only=null; tdlib_only=accessPointRule, bots.setBotSettings, help.configSimple, inputPeerPhotoFileLocationLegacy, inputStickerSetThumbLegacy, invokeWithApnsSecretPrefix, invokeWithBusinessConnectionPrefix, invokeWithGooglePlayIntegrityPrefix, invokeWithReCaptchaPrefix, ipPort, ipPortSecret
