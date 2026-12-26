---
title: "account.createTheme"
description: "Telegram function account.createTheme() returning Theme."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "account.createTheme"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "account"
layer: 238
schema_source: "tdlib"
constructor_id: "0x652e4400"
---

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

[`Theme`](/reference/telegram/types/results/theme/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`THEME_MIME_INVALID`](/reference/telegram/errors/theme-mime-invalid/) | The theme's MIME type is invalid. |
| 400 | [`THEME_TITLE_INVALID`](/reference/telegram/errors/theme-title-invalid/) | The specified theme title is invalid. |
| 401 | [`AUTH_KEY_UNREGISTERED`](/reference/telegram/errors/auth-key-unregistered/) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

[`InputDocument`](/reference/telegram/types/results/input-document/), [`InputThemeSettings`](/reference/telegram/types/results/input-theme-settings/)
Known selected constructors: [`inputDocument`](/reference/telegram/types/base/input-document/), [`inputDocumentEmpty`](/reference/telegram/types/base/input-document-empty/), [`inputThemeSettings`](/reference/telegram/types/base/input-theme-settings/)

## Returned types

[`Theme`](/reference/telegram/types/results/theme/)
Known selected constructors: [`theme`](/reference/telegram/types/base/theme/)

## Related methods

[`account.getTheme()`](/reference/telegram/functions/account/get-theme/), [`account.saveMusic()`](/reference/telegram/functions/account/save-music/), [`account.saveRingtone()`](/reference/telegram/functions/account/save-ringtone/), [`account.updateTheme()`](/reference/telegram/functions/account/update-theme/), [`messages.faveSticker()`](/reference/telegram/functions/messages/fave-sticker/), [`messages.reportMusicListen()`](/reference/telegram/functions/messages/report-music-listen/), [`messages.saveGif()`](/reference/telegram/functions/messages/save-gif/), [`messages.saveRecentSticker()`](/reference/telegram/functions/messages/save-recent-sticker/), [`stickers.changeSticker()`](/reference/telegram/functions/stickers/change-sticker/), [`stickers.changeStickerPosition()`](/reference/telegram/functions/stickers/change-sticker-position/), [`stickers.createStickerSet()`](/reference/telegram/functions/stickers/create-sticker-set/), [`stickers.removeStickerFromSet()`](/reference/telegram/functions/stickers/remove-sticker-from-set/), [`stickers.replaceSticker()`](/reference/telegram/functions/stickers/replace-sticker/), [`stickers.setStickerSetThumb()`](/reference/telegram/functions/stickers/set-sticker-set-thumb/), [`stories.editStory()`](/reference/telegram/functions/stories/edit-story/), [`stories.sendStory()`](/reference/telegram/functions/stories/send-story/), [`users.getSavedMusicByID()`](/reference/telegram/functions/users/get-saved-music-by-id/)

## Availability evidence

- user only

[Schema sources](/reference/telegram/#provenance)
