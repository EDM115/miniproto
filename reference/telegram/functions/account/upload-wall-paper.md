# account.uploadWallPaper()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/account/upload-wall-paper/

## Signature

```tl
account.uploadWallPaper#e39a8f03 flags:# for_chat:flags.0?true file:InputFile mime_type:string settings:WallPaperSettings = WallPaper;
```

## Result type

`WallPaper`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| for_chat | flags.0?true | flags.0 | — |  |
| file | InputFile | — | — |  |
| mime_type | string | — | — |  |
| settings | WallPaperSettings | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| for_chat | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.functions import AccountUploadWallPaper
```

Public access: `miniproto.raw.functions.AccountUploadWallPaper`.

## Result family

[`WallPaper`](https://edm115.github.io/miniproto/reference/telegram/types/results/wall-paper.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`WALLPAPER_FILE_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/wallpaper-file-invalid.md) | The specified wallpaper file is invalid. |
| 400 | [`WALLPAPER_MIME_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/wallpaper-mime-invalid.md) | The specified wallpaper MIME type is invalid. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

[`InputFile`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-file.md), [`WallPaperSettings`](https://edm115.github.io/miniproto/reference/telegram/types/results/wall-paper-settings.md)
Known selected constructors: [`inputFile`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-file.md), [`inputFileBig`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-file-big.md), [`inputFileStoryDocument`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-file-story-document.md), [`wallPaperSettings`](https://edm115.github.io/miniproto/reference/telegram/types/base/wall-paper-settings.md)

## Returned types

[`WallPaper`](https://edm115.github.io/miniproto/reference/telegram/types/results/wall-paper.md)
Known selected constructors: [`wallPaper`](https://edm115.github.io/miniproto/reference/telegram/types/base/wall-paper.md), [`wallPaperNoFile`](https://edm115.github.io/miniproto/reference/telegram/types/base/wall-paper-no-file.md)

## Related methods

[`account.getMultiWallPapers()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/get-multi-wall-papers.md), [`account.getWallPaper()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/get-wall-paper.md), [`account.installWallPaper()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/install-wall-paper.md), [`account.saveWallPaper()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/save-wall-paper.md), [`account.uploadRingtone()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/upload-ringtone.md), [`account.uploadTheme()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/upload-theme.md), [`messages.initHistoryImport()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/init-history-import.md), [`messages.setChatWallPaper()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/set-chat-wall-paper.md), [`messages.transcribeAudioFile()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/transcribe-audio-file.md), [`phone.saveCallLog()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/save-call-log.md), [`photos.uploadContactProfilePhoto()`](https://edm115.github.io/miniproto/reference/telegram/functions/photos/upload-contact-profile-photo.md), [`photos.uploadProfilePhoto()`](https://edm115.github.io/miniproto/reference/telegram/functions/photos/upload-profile-photo.md)

## Availability evidence

- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
