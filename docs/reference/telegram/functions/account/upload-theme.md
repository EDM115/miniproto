---
title: "account.uploadTheme"
description: "No description provided by the pinned schema."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "account.uploadTheme"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "account"
schema_source: "tdlib"
constructor_id: "0x1c3db333"
---

# `account.uploadTheme`

No description provided by the pinned schema.

## Signature

```tl
account.uploadTheme#1c3db333 flags:# file:InputFile thumb:flags.0?InputFile file_name:string mime_type:string = Document;
```

## Result type

`Document`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — | No description provided by the pinned schema. |
| file | InputFile | — | — | No description provided by the pinned schema. |
| thumb | flags.0?InputFile | flags.0 | — | No description provided by the pinned schema. |
| file_name | string | — | — | No description provided by the pinned schema. |
| mime_type | string | — | — | No description provided by the pinned schema. |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| thumb | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.functions import AccountUploadTheme
```

Public access: `miniproto.raw.functions.AccountUploadTheme`.

## Class reference

```python
from miniproto.raw.functions import AccountUploadTheme

# Refer to the raw request class without constructing it or calling Telegram
request_type = AccountUploadTheme
```

## Result family

[`Document`](/reference/telegram/types/results/document/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`THEME_FILE_INVALID`](/reference/telegram/errors/theme-file-invalid/) | Invalid theme file provided. |
| 400 | [`THEME_MIME_INVALID`](/reference/telegram/errors/theme-mime-invalid/) | The theme's MIME type is invalid. |
| 401 | [`AUTH_KEY_UNREGISTERED`](/reference/telegram/errors/auth-key-unregistered/) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

[`InputFile`](/reference/telegram/types/results/input-file/)
Known selected constructors: [`inputFile`](/reference/telegram/types/base/input-file/), [`inputFileBig`](/reference/telegram/types/base/input-file-big/), [`inputFileStoryDocument`](/reference/telegram/types/base/input-file-story-document/)

## Returned types

[`Document`](/reference/telegram/types/results/document/)
Known selected constructors: [`document`](/reference/telegram/types/base/document/), [`documentEmpty`](/reference/telegram/types/base/document-empty/)

## Related methods

[`account.uploadRingtone`](/reference/telegram/functions/account/upload-ringtone/), [`account.uploadWallPaper`](/reference/telegram/functions/account/upload-wall-paper/), [`messages.getCustomEmojiDocuments`](/reference/telegram/functions/messages/get-custom-emoji-documents/), [`messages.getDocumentByHash`](/reference/telegram/functions/messages/get-document-by-hash/), [`messages.initHistoryImport`](/reference/telegram/functions/messages/init-history-import/), [`messages.transcribeAudioFile`](/reference/telegram/functions/messages/transcribe-audio-file/), [`phone.saveCallLog`](/reference/telegram/functions/phone/save-call-log/), [`photos.uploadContactProfilePhoto`](/reference/telegram/functions/photos/upload-contact-profile-photo/), [`photos.uploadProfilePhoto`](/reference/telegram/functions/photos/upload-profile-photo/)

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
