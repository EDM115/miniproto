# inputDocument

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/input-document/

## Signature

```tl
inputDocument#1abfb575 id:long access_hash:long file_reference:bytes = InputDocument;
```

## Result type

`InputDocument`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| id | long | — | — |  |
| access_hash | long | — | — |  |
| file_reference | bytes | — | — |  |

## Python binding

```python
from miniproto.raw.types import InputDocument
```

Public access: `miniproto.raw.types.InputDocument`.

## Result family

[`InputDocument`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-document.md)

## Relationships

- Result family: [`InputDocument`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-document.md)
- Related constructors: [`inputDocumentEmpty`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-document-empty.md)
- Accepted by: [`account.createTheme()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/create-theme.md), [`account.saveMusic()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/save-music.md), [`account.saveRingtone()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/save-ringtone.md), [`account.updateTheme()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/update-theme.md), [`messages.faveSticker()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/fave-sticker.md), [`messages.reportMusicListen()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/report-music-listen.md), [`messages.saveGif()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/save-gif.md), [`messages.saveRecentSticker()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/save-recent-sticker.md), [`stickers.changeSticker()`](https://edm115.github.io/miniproto/reference/telegram/functions/stickers/change-sticker.md), [`stickers.changeStickerPosition()`](https://edm115.github.io/miniproto/reference/telegram/functions/stickers/change-sticker-position.md), [`stickers.createStickerSet()`](https://edm115.github.io/miniproto/reference/telegram/functions/stickers/create-sticker-set.md), [`stickers.removeStickerFromSet()`](https://edm115.github.io/miniproto/reference/telegram/functions/stickers/remove-sticker-from-set.md), [`stickers.replaceSticker()`](https://edm115.github.io/miniproto/reference/telegram/functions/stickers/replace-sticker.md), [`stickers.setStickerSetThumb()`](https://edm115.github.io/miniproto/reference/telegram/functions/stickers/set-sticker-set-thumb.md), [`stories.editStory()`](https://edm115.github.io/miniproto/reference/telegram/functions/stories/edit-story.md), [`stories.sendStory()`](https://edm115.github.io/miniproto/reference/telegram/functions/stories/send-story.md), [`users.getSavedMusicByID()`](https://edm115.github.io/miniproto/reference/telegram/functions/users/get-saved-music-by-id.md), [`inputBotInlineResultDocument`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-bot-inline-result-document.md), [`inputBusinessIntro`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-business-intro.md), [`inputFileStoryDocument`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-file-story-document.md), [`inputMediaDocument`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-media-document.md), [`inputMediaPhoto`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-media-photo.md), [`inputMediaUploadedDocument`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-media-uploaded-document.md), [`inputMediaUploadedPhoto`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-media-uploaded-photo.md), [`inputRichFileDocument`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-rich-file-document.md), [`inputRichMessage`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-rich-message.md), [`inputStickerSetItem`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-sticker-set-item.md), [`inputStickeredMediaDocument`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-stickered-media-document.md), [`inputWebFileAudioAlbumThumbLocation`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-web-file-audio-album-thumb-location.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
