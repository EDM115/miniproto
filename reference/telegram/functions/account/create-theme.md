# account.createTheme()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/account/create-theme/

## Signature

```tl
account.createTheme#652e4400 flags:# slug:string title:string document:flags.2?InputDocument settings:flags.3?Vector<InputThemeSettings> = Theme;
```

## Result type

`Theme`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| slug | string | — | — |  |
| title | string | — | — |  |
| document | flags.2?InputDocument | flags.2 | — |  |
| settings | flags.3?Vector<InputThemeSettings> | flags.3 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| document | 2 | Controlled by `flags`; present when this bit is set. |
| settings | 3 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.functions import AccountCreateTheme
```

Public access: `miniproto.raw.functions.AccountCreateTheme`.

## Result family

[`Theme`](https://edm115.github.io/miniproto/reference/telegram/types/results/theme.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`THEME_MIME_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/theme-mime-invalid.md) | The theme's MIME type is invalid. |
| 400 | [`THEME_TITLE_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/theme-title-invalid.md) | The specified theme title is invalid. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

[`InputDocument`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-document.md), [`InputThemeSettings`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-theme-settings.md)
Known selected constructors: [`inputDocument`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-document.md), [`inputDocumentEmpty`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-document-empty.md), [`inputThemeSettings`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-theme-settings.md)

## Returned types

[`Theme`](https://edm115.github.io/miniproto/reference/telegram/types/results/theme.md)
Known selected constructors: [`theme`](https://edm115.github.io/miniproto/reference/telegram/types/base/theme.md)

## Related methods

[`account.getTheme()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/get-theme.md), [`account.saveMusic()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/save-music.md), [`account.saveRingtone()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/save-ringtone.md), [`account.updateTheme()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/update-theme.md), [`messages.faveSticker()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/fave-sticker.md), [`messages.reportMusicListen()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/report-music-listen.md), [`messages.saveGif()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/save-gif.md), [`messages.saveRecentSticker()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/save-recent-sticker.md), [`stickers.changeSticker()`](https://edm115.github.io/miniproto/reference/telegram/functions/stickers/change-sticker.md), [`stickers.changeStickerPosition()`](https://edm115.github.io/miniproto/reference/telegram/functions/stickers/change-sticker-position.md), [`stickers.createStickerSet()`](https://edm115.github.io/miniproto/reference/telegram/functions/stickers/create-sticker-set.md), [`stickers.removeStickerFromSet()`](https://edm115.github.io/miniproto/reference/telegram/functions/stickers/remove-sticker-from-set.md), [`stickers.replaceSticker()`](https://edm115.github.io/miniproto/reference/telegram/functions/stickers/replace-sticker.md), [`stickers.setStickerSetThumb()`](https://edm115.github.io/miniproto/reference/telegram/functions/stickers/set-sticker-set-thumb.md), [`stories.editStory()`](https://edm115.github.io/miniproto/reference/telegram/functions/stories/edit-story.md), [`stories.sendStory()`](https://edm115.github.io/miniproto/reference/telegram/functions/stories/send-story.md), [`users.getSavedMusicByID()`](https://edm115.github.io/miniproto/reference/telegram/functions/users/get-saved-music-by-id.md)

## Availability evidence

- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
