---
title: "inputFile"
description: "Telegram type inputFile returning InputFile."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "inputFile"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0xf52ff27f"
---

## Signature

```tl
inputFile#f52ff27f id:long parts:int name:string md5_checksum:string = InputFile;
```

## Result type

`InputFile`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| id | long | — | — |  |
| parts | int | — | — |  |
| name | string | — | — |  |
| md5_checksum | string | — | — |  |

## Python binding

```python
from miniproto.raw.types import InputFile
```

Public access: `miniproto.raw.types.InputFile`.

## Result family

[`InputFile`](/reference/telegram/types/results/input-file/)

## Relationships

- Result family: [`InputFile`](/reference/telegram/types/results/input-file/)
- Related constructors: [`inputFileBig`](/reference/telegram/types/base/input-file-big/), [`inputFileStoryDocument`](/reference/telegram/types/base/input-file-story-document/)
- Accepted by: [`account.uploadRingtone()`](/reference/telegram/functions/account/upload-ringtone/), [`account.uploadTheme()`](/reference/telegram/functions/account/upload-theme/), [`account.uploadWallPaper()`](/reference/telegram/functions/account/upload-wall-paper/), [`messages.initHistoryImport()`](/reference/telegram/functions/messages/init-history-import/), [`messages.transcribeAudioFile()`](/reference/telegram/functions/messages/transcribe-audio-file/), [`phone.saveCallLog()`](/reference/telegram/functions/phone/save-call-log/), [`photos.uploadContactProfilePhoto()`](/reference/telegram/functions/photos/upload-contact-profile-photo/), [`photos.uploadProfilePhoto()`](/reference/telegram/functions/photos/upload-profile-photo/), [`inputChatUploadedPhoto`](/reference/telegram/types/base/input-chat-uploaded-photo/), [`inputMediaUploadedDocument`](/reference/telegram/types/base/input-media-uploaded-document/), [`inputMediaUploadedPhoto`](/reference/telegram/types/base/input-media-uploaded-photo/)

[Schema sources](/reference/telegram/#provenance)
