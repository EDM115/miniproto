---
title: "inputFileStoryDocument"
description: "Telegram type inputFileStoryDocument returning InputFile."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "inputFileStoryDocument"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x62dc8b48"
---

## Signature

```tl
inputFileStoryDocument#62dc8b48 id:InputDocument = InputFile;
```

## Result type

`InputFile`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| id | InputDocument | — | — |  |

## Python binding

```python
from miniproto.raw.types import InputFileStoryDocument
```

Public access: `miniproto.raw.types.InputFileStoryDocument`.

## Result family

[`InputFile`](/reference/telegram/types/results/input-file/)

## Relationships

- Result family: [`InputFile`](/reference/telegram/types/results/input-file/)
- Related constructors: [`inputFile`](/reference/telegram/types/base/input-file/), [`inputFileBig`](/reference/telegram/types/base/input-file-big/)
- Accepted by: [`account.uploadRingtone()`](/reference/telegram/functions/account/upload-ringtone/), [`account.uploadTheme()`](/reference/telegram/functions/account/upload-theme/), [`account.uploadWallPaper()`](/reference/telegram/functions/account/upload-wall-paper/), [`messages.initHistoryImport()`](/reference/telegram/functions/messages/init-history-import/), [`messages.transcribeAudioFile()`](/reference/telegram/functions/messages/transcribe-audio-file/), [`phone.saveCallLog()`](/reference/telegram/functions/phone/save-call-log/), [`photos.uploadContactProfilePhoto()`](/reference/telegram/functions/photos/upload-contact-profile-photo/), [`photos.uploadProfilePhoto()`](/reference/telegram/functions/photos/upload-profile-photo/), [`inputChatUploadedPhoto`](/reference/telegram/types/base/input-chat-uploaded-photo/), [`inputMediaUploadedDocument`](/reference/telegram/types/base/input-media-uploaded-document/), [`inputMediaUploadedPhoto`](/reference/telegram/types/base/input-media-uploaded-photo/)

[Schema sources](/reference/telegram/#provenance)
