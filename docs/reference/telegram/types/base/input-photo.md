---
title: "inputPhoto"
description: "No description provided by the pinned schema."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "inputPhoto"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
schema_source: "tdlib"
constructor_id: "0x3bb3b94a"
---

# `inputPhoto`

No description provided by the pinned schema.

## Signature

```tl
inputPhoto#3bb3b94a id:long access_hash:long file_reference:bytes = InputPhoto;
```

## Result type

`InputPhoto`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| id | long | — | — | No description provided by the pinned schema. |
| access_hash | long | — | — | No description provided by the pinned schema. |
| file_reference | bytes | — | — | No description provided by the pinned schema. |

## Python binding

```python
from miniproto.raw.types import InputPhoto
```

Public access: `miniproto.raw.types.InputPhoto`.

## Class reference

```python
from miniproto.raw.types import InputPhoto

# Refer to the raw constructor class without constructing it or calling Telegram
constructor_type = InputPhoto
```

## Result family

[`InputPhoto`](/reference/telegram/types/results/input-photo/)

## Relationships

- Result family: [`InputPhoto`](/reference/telegram/types/results/input-photo/)
- Related constructors: [`inputPhotoEmpty`](/reference/telegram/types/base/input-photo-empty/)
- Accepted by: [`account.reportProfilePhoto`](/reference/telegram/functions/account/report-profile-photo/), [`photos.deletePhotos`](/reference/telegram/functions/photos/delete-photos/), [`photos.updateProfilePhoto`](/reference/telegram/functions/photos/update-profile-photo/), [`inputBotInlineResultPhoto`](/reference/telegram/types/base/input-bot-inline-result-photo/), [`inputChatPhoto`](/reference/telegram/types/base/input-chat-photo/), [`inputMediaDocument`](/reference/telegram/types/base/input-media-document/), [`inputMediaDocumentExternal`](/reference/telegram/types/base/input-media-document-external/), [`inputMediaPhoto`](/reference/telegram/types/base/input-media-photo/), [`inputMediaUploadedDocument`](/reference/telegram/types/base/input-media-uploaded-document/), [`inputRichFilePhoto`](/reference/telegram/types/base/input-rich-file-photo/), [`inputRichMessage`](/reference/telegram/types/base/input-rich-message/), [`inputStickeredMediaPhoto`](/reference/telegram/types/base/input-stickered-media-photo/)

## Provenance

- structural source: `tdlib`
- canonical schema: https://raw.githubusercontent.com/tdlib/td/refs/heads/master/td/generate/scheme/telegram_api.tl
- prose merge precedence: TDLib → Telegram Desktop → Core JSON
- source note: Canonical structure is the pinned TDLib telegram_api.tl; Layer 234 comes only from the matching Telegram Desktop end-of-file marker; core.telegram.org inputs enrich documentation and RPC error metadata without overriding structure.

## Source-diff notes

- tdlib_vs_core: changed_count=77; core_only_count=18; overlap_count=2338; tdlib_only_count=307
- tdlib_vs_tdesktop: changed_count=0; overlap_count=2634; tdesktop_only=null; tdlib_only=accessPointRule, bots.setBotSettings, help.configSimple, inputPeerPhotoFileLocationLegacy, inputStickerSetThumbLegacy, invokeWithApnsSecretPrefix, invokeWithBusinessConnectionPrefix, invokeWithGooglePlayIntegrityPrefix, invokeWithReCaptchaPrefix, ipPort, ipPortSecret
