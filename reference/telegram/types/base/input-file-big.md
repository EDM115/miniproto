# inputFileBig

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/input-file-big/

## Signature

```tl
inputFileBig#fa4f0bb5 id:long parts:int name:string = InputFile;
```

## Result type

`InputFile`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| id | long | — | — |  |
| parts | int | — | — |  |
| name | string | — | — |  |

## Python binding

```python
from miniproto.raw.types import InputFileBig
```

Public access: `miniproto.raw.types.InputFileBig`.

## Result family

[`InputFile`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-file.md)

## Relationships

- Result family: [`InputFile`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-file.md)
- Related constructors: [`inputFile`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-file.md), [`inputFileStoryDocument`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-file-story-document.md)
- Accepted by: [`account.uploadRingtone()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/upload-ringtone.md), [`account.uploadTheme()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/upload-theme.md), [`account.uploadWallPaper()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/upload-wall-paper.md), [`messages.initHistoryImport()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/init-history-import.md), [`messages.transcribeAudioFile()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/transcribe-audio-file.md), [`phone.saveCallLog()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/save-call-log.md), [`photos.uploadContactProfilePhoto()`](https://edm115.github.io/miniproto/reference/telegram/functions/photos/upload-contact-profile-photo.md), [`photos.uploadProfilePhoto()`](https://edm115.github.io/miniproto/reference/telegram/functions/photos/upload-profile-photo.md), [`inputChatUploadedPhoto`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-chat-uploaded-photo.md), [`inputMediaUploadedDocument`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-media-uploaded-document.md), [`inputMediaUploadedPhoto`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-media-uploaded-photo.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
