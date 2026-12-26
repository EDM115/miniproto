# stickers.changeSticker()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/stickers/change-sticker/

## Signature

```tl
stickers.changeSticker#f5537ebc flags:# sticker:InputDocument emoji:flags.0?string mask_coords:flags.1?MaskCoords keywords:flags.2?string = messages.StickerSet;
```

## Result type

`messages.StickerSet`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| sticker | InputDocument | — | — |  |
| emoji | flags.0?string | flags.0 | — |  |
| mask_coords | flags.1?MaskCoords | flags.1 | — |  |
| keywords | flags.2?string | flags.2 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| emoji | 0 | Controlled by `flags`; present when this bit is set. |
| mask_coords | 1 | Controlled by `flags`; present when this bit is set. |
| keywords | 2 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.functions import StickersChangeSticker
```

Public access: `miniproto.raw.functions.StickersChangeSticker`.

## Result family

[`messages.StickerSet`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-sticker-set.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`STICKER_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/sticker-invalid.md) | The provided sticker is invalid. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

[`InputDocument`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-document.md), [`MaskCoords`](https://edm115.github.io/miniproto/reference/telegram/types/results/mask-coords.md)
Known selected constructors: [`inputDocument`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-document.md), [`inputDocumentEmpty`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-document-empty.md), [`maskCoords`](https://edm115.github.io/miniproto/reference/telegram/types/base/mask-coords.md)

## Returned types

[`messages.StickerSet`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-sticker-set.md)
Known selected constructors: [`messages.stickerSet`](https://edm115.github.io/miniproto/reference/telegram/types/messages/sticker-set.md), [`messages.stickerSetNotModified`](https://edm115.github.io/miniproto/reference/telegram/types/messages/sticker-set-not-modified.md)

## Related methods

[`account.createTheme()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/create-theme.md), [`account.saveMusic()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/save-music.md), [`account.saveRingtone()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/save-ringtone.md), [`account.updateTheme()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/update-theme.md), [`messages.faveSticker()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/fave-sticker.md), [`messages.getStickerSet()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-sticker-set.md), [`messages.reportMusicListen()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/report-music-listen.md), [`messages.saveGif()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/save-gif.md), [`messages.saveRecentSticker()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/save-recent-sticker.md), [`stickers.addStickerToSet()`](https://edm115.github.io/miniproto/reference/telegram/functions/stickers/add-sticker-to-set.md), [`stickers.changeStickerPosition()`](https://edm115.github.io/miniproto/reference/telegram/functions/stickers/change-sticker-position.md), [`stickers.createStickerSet()`](https://edm115.github.io/miniproto/reference/telegram/functions/stickers/create-sticker-set.md), [`stickers.removeStickerFromSet()`](https://edm115.github.io/miniproto/reference/telegram/functions/stickers/remove-sticker-from-set.md), [`stickers.renameStickerSet()`](https://edm115.github.io/miniproto/reference/telegram/functions/stickers/rename-sticker-set.md), [`stickers.replaceSticker()`](https://edm115.github.io/miniproto/reference/telegram/functions/stickers/replace-sticker.md), [`stickers.setStickerSetThumb()`](https://edm115.github.io/miniproto/reference/telegram/functions/stickers/set-sticker-set-thumb.md), [`stories.editStory()`](https://edm115.github.io/miniproto/reference/telegram/functions/stories/edit-story.md), [`stories.sendStory()`](https://edm115.github.io/miniproto/reference/telegram/functions/stories/send-story.md), [`users.getSavedMusicByID()`](https://edm115.github.io/miniproto/reference/telegram/functions/users/get-saved-music-by-id.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
