---
title: "messages.getEmojiProfilePhotoGroups"
description: "No description provided by the pinned schema."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "messages.getEmojiProfilePhotoGroups"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
schema_source: "tdlib"
constructor_id: "0x21a548f3"
---

# `messages.getEmojiProfilePhotoGroups`

No description provided by the pinned schema.

## Signature

```tl
messages.getEmojiProfilePhotoGroups#21a548f3 hash:int = messages.EmojiGroups;
```

## Result type

`messages.EmojiGroups`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| hash | int | — | — | No description provided by the pinned schema. |

## Python binding

```python
from miniproto.raw.functions import MessagesGetEmojiProfilePhotoGroups
```

Public access: `miniproto.raw.functions.MessagesGetEmojiProfilePhotoGroups`.

## Class reference

```python
from miniproto.raw.functions import MessagesGetEmojiProfilePhotoGroups

# Refer to the raw request class without constructing it or calling Telegram
request_type = MessagesGetEmojiProfilePhotoGroups
```

## Result family

[`messages.EmojiGroups`](/reference/telegram/types/results/messages-emoji-groups/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 401 | [`AUTH_KEY_UNREGISTERED`](/reference/telegram/errors/auth-key-unregistered/) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`messages.EmojiGroups`](/reference/telegram/types/results/messages-emoji-groups/)
Known selected constructors: [`messages.emojiGroups`](/reference/telegram/types/messages/emoji-groups/), [`messages.emojiGroupsNotModified`](/reference/telegram/types/messages/emoji-groups-not-modified/)

## Related methods

[`messages.getEmojiGroups`](/reference/telegram/functions/messages/get-emoji-groups/), [`messages.getEmojiStatusGroups`](/reference/telegram/functions/messages/get-emoji-status-groups/), [`messages.getEmojiStickerGroups`](/reference/telegram/functions/messages/get-emoji-sticker-groups/)

## Availability evidence

- user only

## Provenance

- structural source: `tdlib`
- canonical schema: https://raw.githubusercontent.com/tdlib/td/refs/heads/master/td/generate/scheme/telegram_api.tl
- prose merge precedence: TDLib → Telegram Desktop → Core JSON
- source note: Canonical structure is the pinned TDLib telegram_api.tl; Layer 234 comes only from the matching Telegram Desktop end-of-file marker; core.telegram.org inputs enrich documentation and RPC error metadata without overriding structure.

## Source-diff notes

- tdlib_vs_core: changed_count=77; core_only_count=18; overlap_count=2338; tdlib_only_count=307
- tdlib_vs_tdesktop: changed_count=0; overlap_count=2634; tdesktop_only=null; tdlib_only=accessPointRule, bots.setBotSettings, help.configSimple, inputPeerPhotoFileLocationLegacy, inputStickerSetThumbLegacy, invokeWithApnsSecretPrefix, invokeWithBusinessConnectionPrefix, invokeWithGooglePlayIntegrityPrefix, invokeWithReCaptchaPrefix, ipPort, ipPortSecret
