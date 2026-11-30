---
title: "messages.sponsoredMessagesEmpty"
description: "No description provided by the pinned schema."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "messages.sponsoredMessagesEmpty"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
schema_source: "tdlib"
constructor_id: "0x1839490f"
---

# `messages.sponsoredMessagesEmpty`

No description provided by the pinned schema.

## Signature

```tl
messages.sponsoredMessagesEmpty#1839490f = messages.SponsoredMessages;
```

## Result type

`messages.SponsoredMessages`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| — | — | — | — | This declaration has no parameters. |

## Python binding

```python
from miniproto.raw.types import MessagesSponsoredMessagesEmpty
```

Public access: `miniproto.raw.types.MessagesSponsoredMessagesEmpty`.

## Class reference

```python
from miniproto.raw.types import MessagesSponsoredMessagesEmpty

# Refer to the raw constructor class without constructing it or calling Telegram
constructor_type = MessagesSponsoredMessagesEmpty
```

## Result family

[`messages.SponsoredMessages`](/reference/telegram/types/results/messages-sponsored-messages/)

## Relationships

- Result family: [`messages.SponsoredMessages`](/reference/telegram/types/results/messages-sponsored-messages/)
- Related constructors: [`messages.sponsoredMessages`](/reference/telegram/types/messages/sponsored-messages/)
- Returned by: [`messages.getSponsoredMessages`](/reference/telegram/functions/messages/get-sponsored-messages/)

## Provenance

- structural source: `tdlib`
- canonical schema: https://raw.githubusercontent.com/tdlib/td/refs/heads/master/td/generate/scheme/telegram_api.tl
- prose merge precedence: TDLib → Telegram Desktop → Core JSON
- source note: Canonical structure is the pinned TDLib telegram_api.tl; Layer 234 comes only from the matching Telegram Desktop end-of-file marker; core.telegram.org inputs enrich documentation and RPC error metadata without overriding structure.

## Source-diff notes

- tdlib_vs_core: changed_count=77; core_only_count=18; overlap_count=2338; tdlib_only_count=307
- tdlib_vs_tdesktop: changed_count=0; overlap_count=2634; tdesktop_only=null; tdlib_only=accessPointRule, bots.setBotSettings, help.configSimple, inputPeerPhotoFileLocationLegacy, inputStickerSetThumbLegacy, invokeWithApnsSecretPrefix, invokeWithBusinessConnectionPrefix, invokeWithGooglePlayIntegrityPrefix, invokeWithReCaptchaPrefix, ipPort, ipPortSecret
