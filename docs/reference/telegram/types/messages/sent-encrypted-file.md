---
title: "messages.sentEncryptedFile"
description: "No description provided by the pinned schema."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "messages.sentEncryptedFile"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
schema_source: "tdlib"
constructor_id: "0x9493ff32"
---

# `messages.sentEncryptedFile`

No description provided by the pinned schema.

## Signature

```tl
messages.sentEncryptedFile#9493ff32 date:int file:EncryptedFile = messages.SentEncryptedMessage;
```

## Result type

`messages.SentEncryptedMessage`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| date | int | — | — | No description provided by the pinned schema. |
| file | EncryptedFile | — | — | No description provided by the pinned schema. |

## Python binding

```python
from miniproto.raw.types import MessagesSentEncryptedFile
```

Public access: `miniproto.raw.types.MessagesSentEncryptedFile`.

## Class reference

```python
from miniproto.raw.types import MessagesSentEncryptedFile

# Refer to the raw constructor class without constructing it or calling Telegram
constructor_type = MessagesSentEncryptedFile
```

## Result family

[`messages.SentEncryptedMessage`](/reference/telegram/types/results/messages-sent-encrypted-message/)

## Relationships

- Result family: [`messages.SentEncryptedMessage`](/reference/telegram/types/results/messages-sent-encrypted-message/)
- Related constructors: [`messages.sentEncryptedMessage`](/reference/telegram/types/messages/sent-encrypted-message/)
- Returned by: [`messages.sendEncrypted`](/reference/telegram/functions/messages/send-encrypted/), [`messages.sendEncryptedFile`](/reference/telegram/functions/messages/send-encrypted-file/), [`messages.sendEncryptedService`](/reference/telegram/functions/messages/send-encrypted-service/)

## Provenance

- structural source: `tdlib`
- canonical schema: https://raw.githubusercontent.com/tdlib/td/refs/heads/master/td/generate/scheme/telegram_api.tl
- prose merge precedence: TDLib → Telegram Desktop → Core JSON
- source note: Canonical structure is the pinned TDLib telegram_api.tl; Layer 234 comes only from the matching Telegram Desktop end-of-file marker; core.telegram.org inputs enrich documentation and RPC error metadata without overriding structure.

## Source-diff notes

- tdlib_vs_core: changed_count=77; core_only_count=18; overlap_count=2338; tdlib_only_count=307
- tdlib_vs_tdesktop: changed_count=0; overlap_count=2634; tdesktop_only=null; tdlib_only=accessPointRule, bots.setBotSettings, help.configSimple, inputPeerPhotoFileLocationLegacy, inputStickerSetThumbLegacy, invokeWithApnsSecretPrefix, invokeWithBusinessConnectionPrefix, invokeWithGooglePlayIntegrityPrefix, invokeWithReCaptchaPrefix, ipPort, ipPortSecret
