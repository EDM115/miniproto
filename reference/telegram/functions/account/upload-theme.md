# account.uploadTheme()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/account/upload-theme/

## Signature

```tl
account.uploadTheme#1c3db333 flags:# file:InputFile thumb:flags.0?InputFile file_name:string mime_type:string = Document;
```

## Result type

`Document`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| file | InputFile | — | — |  |
| thumb | flags.0?InputFile | flags.0 | — |  |
| file_name | string | — | — |  |
| mime_type | string | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| thumb | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.functions import AccountUploadTheme
```

Public access: `miniproto.raw.functions.AccountUploadTheme`.

## Result family

[`Document`](https://edm115.github.io/miniproto/reference/telegram/types/results/document.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`THEME_FILE_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/theme-file-invalid.md) | Invalid theme file provided. |
| 400 | [`THEME_MIME_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/theme-mime-invalid.md) | The theme's MIME type is invalid. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

[`InputFile`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-file.md)
Known selected constructors: [`inputFile`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-file.md), [`inputFileBig`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-file-big.md), [`inputFileStoryDocument`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-file-story-document.md)

## Returned types

[`Document`](https://edm115.github.io/miniproto/reference/telegram/types/results/document.md)
Known selected constructors: [`document`](https://edm115.github.io/miniproto/reference/telegram/types/base/document.md), [`documentEmpty`](https://edm115.github.io/miniproto/reference/telegram/types/base/document-empty.md)

## Related methods

[`account.uploadRingtone()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/upload-ringtone.md), [`account.uploadWallPaper()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/upload-wall-paper.md), [`messages.getCustomEmojiDocuments()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-custom-emoji-documents.md), [`messages.getDocumentByHash()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-document-by-hash.md), [`messages.initHistoryImport()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/init-history-import.md), [`messages.transcribeAudioFile()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/transcribe-audio-file.md), [`phone.saveCallLog()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/save-call-log.md), [`photos.uploadContactProfilePhoto()`](https://edm115.github.io/miniproto/reference/telegram/functions/photos/upload-contact-profile-photo.md), [`photos.uploadProfilePhoto()`](https://edm115.github.io/miniproto/reference/telegram/functions/photos/upload-profile-photo.md)

## Availability evidence

- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
