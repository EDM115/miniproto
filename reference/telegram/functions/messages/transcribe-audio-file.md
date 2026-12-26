# messages.transcribeAudioFile()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/messages/transcribe-audio-file/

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

[`messages.TranscribedAudio`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-transcribed-audio.md)

## RPC errors

No RPC errors are mapped to this method by the pinned error database.

## Accepted types

[`InputFile`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-file.md)
Known selected constructors: [`inputFile`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-file.md), [`inputFileBig`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-file-big.md), [`inputFileStoryDocument`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-file-story-document.md)

## Returned types

[`messages.TranscribedAudio`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-transcribed-audio.md)
Known selected constructors: [`messages.transcribedAudio`](https://edm115.github.io/miniproto/reference/telegram/types/messages/transcribed-audio.md)

## Related methods

[`account.uploadRingtone()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/upload-ringtone.md), [`account.uploadTheme()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/upload-theme.md), [`account.uploadWallPaper()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/upload-wall-paper.md), [`messages.initHistoryImport()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/init-history-import.md), [`messages.transcribeAudio()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/transcribe-audio.md), [`phone.saveCallLog()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/save-call-log.md), [`photos.uploadContactProfilePhoto()`](https://edm115.github.io/miniproto/reference/telegram/functions/photos/upload-contact-profile-photo.md), [`photos.uploadProfilePhoto()`](https://edm115.github.io/miniproto/reference/telegram/functions/photos/upload-profile-photo.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
