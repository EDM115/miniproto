---
title: "messages.transcribeAudioFile"
description: "Telegram function messages.transcribeAudioFile() returning messages.TranscribedAudio."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "messages.transcribeAudioFile"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0x072d2ef7"
---

## Signature

```tl
messages.transcribeAudioFile#072d2ef7 file:InputFile = messages.TranscribedAudio;
```

## Result type

`messages.TranscribedAudio`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| file | InputFile | — | — |  |

## Python binding

```python
from miniproto.raw.functions import MessagesTranscribeAudioFile
```

Public access: `miniproto.raw.functions.MessagesTranscribeAudioFile`.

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

[`account.uploadRingtone()`](/reference/telegram/functions/account/upload-ringtone/), [`account.uploadTheme()`](/reference/telegram/functions/account/upload-theme/), [`account.uploadWallPaper()`](/reference/telegram/functions/account/upload-wall-paper/), [`messages.initHistoryImport()`](/reference/telegram/functions/messages/init-history-import/), [`messages.transcribeAudio()`](/reference/telegram/functions/messages/transcribe-audio/), [`phone.saveCallLog()`](/reference/telegram/functions/phone/save-call-log/), [`photos.uploadContactProfilePhoto()`](/reference/telegram/functions/photos/upload-contact-profile-photo/), [`photos.uploadProfilePhoto()`](/reference/telegram/functions/photos/upload-profile-photo/)

[Schema sources](/reference/telegram/#provenance)
