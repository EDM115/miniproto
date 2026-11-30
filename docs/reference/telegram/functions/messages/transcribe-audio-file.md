---
title: "messages.transcribeAudioFile"
description: "No description provided by the pinned schema."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "messages.transcribeAudioFile"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
schema_source: "tdlib"
constructor_id: "0x072d2ef7"
---

# `messages.transcribeAudioFile`

No description provided by the pinned schema.

## Signature

```tl
messages.transcribeAudioFile#072d2ef7 file:InputFile = messages.TranscribedAudio;
```

## Result type

`messages.TranscribedAudio`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| file | InputFile | — | — | No description provided by the pinned schema. |

## Python binding

```python
from miniproto.raw.functions import MessagesTranscribeAudioFile
```

Public access: `miniproto.raw.functions.MessagesTranscribeAudioFile`.

## Class reference

```python
from miniproto.raw.functions import MessagesTranscribeAudioFile

# Refer to the raw request class without constructing it or calling Telegram
request_type = MessagesTranscribeAudioFile
```

## Result family

[`messages.TranscribedAudio`](/reference/telegram/types/results/messages-transcribed-audio/)

## RPC errors

No RPC errors are mapped to this method by the pinned error database.

## Accepted types

[`InputFile`](/reference/telegram/types/results/input-file/)
Known selected constructors: [`inputFile`](/reference/telegram/types/base/input-file/), [`inputFileBig`](/reference/telegram/types/base/input-file-big/), [`inputFileStoryDocument`](/reference/telegram/types/base/input-file-story-document/)

## Returned types

[`messages.TranscribedAudio`](/reference/telegram/types/results/messages-transcribed-audio/)
Known selected constructors: [`messages.transcribedAudio`](/reference/telegram/types/messages/transcribed-audio/)

## Related methods

[`account.uploadRingtone`](/reference/telegram/functions/account/upload-ringtone/), [`account.uploadTheme`](/reference/telegram/functions/account/upload-theme/), [`account.uploadWallPaper`](/reference/telegram/functions/account/upload-wall-paper/), [`messages.initHistoryImport`](/reference/telegram/functions/messages/init-history-import/), [`messages.transcribeAudio`](/reference/telegram/functions/messages/transcribe-audio/), [`phone.saveCallLog`](/reference/telegram/functions/phone/save-call-log/), [`photos.uploadContactProfilePhoto`](/reference/telegram/functions/photos/upload-contact-profile-photo/), [`photos.uploadProfilePhoto`](/reference/telegram/functions/photos/upload-profile-photo/)

## Provenance

- structural source: `tdlib`
- canonical schema: https://raw.githubusercontent.com/tdlib/td/refs/heads/master/td/generate/scheme/telegram_api.tl
- prose merge precedence: TDLib → Telegram Desktop → Core JSON
- source note: Canonical structure is the pinned TDLib telegram_api.tl; Layer 234 comes only from the matching Telegram Desktop end-of-file marker; core.telegram.org inputs enrich documentation and RPC error metadata without overriding structure.

## Source-diff notes

- tdlib_vs_core: changed_count=77; core_only_count=18; overlap_count=2338; tdlib_only_count=307
- tdlib_vs_tdesktop: changed_count=0; overlap_count=2634; tdesktop_only=null; tdlib_only=accessPointRule, bots.setBotSettings, help.configSimple, inputPeerPhotoFileLocationLegacy, inputStickerSetThumbLegacy, invokeWithApnsSecretPrefix, invokeWithBusinessConnectionPrefix, invokeWithGooglePlayIntegrityPrefix, invokeWithReCaptchaPrefix, ipPort, ipPortSecret
