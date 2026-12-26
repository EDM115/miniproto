---
title: "stickers.changeSticker"
description: "Telegram function stickers.changeSticker() returning messages.StickerSet."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "stickers.changeSticker"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "stickers"
layer: 238
schema_source: "tdlib"
constructor_id: "0xf5537ebc"
---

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

[`messages.StickerSet`](/reference/telegram/types/results/messages-sticker-set/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`STICKER_INVALID`](/reference/telegram/errors/sticker-invalid/) | The provided sticker is invalid. |
| 401 | [`AUTH_KEY_UNREGISTERED`](/reference/telegram/errors/auth-key-unregistered/) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

[`InputDocument`](/reference/telegram/types/results/input-document/), [`MaskCoords`](/reference/telegram/types/results/mask-coords/)
Known selected constructors: [`inputDocument`](/reference/telegram/types/base/input-document/), [`inputDocumentEmpty`](/reference/telegram/types/base/input-document-empty/), [`maskCoords`](/reference/telegram/types/base/mask-coords/)

## Returned types

[`messages.StickerSet`](/reference/telegram/types/results/messages-sticker-set/)
Known selected constructors: [`messages.stickerSet`](/reference/telegram/types/messages/sticker-set/), [`messages.stickerSetNotModified`](/reference/telegram/types/messages/sticker-set-not-modified/)

## Related methods

[`account.createTheme()`](/reference/telegram/functions/account/create-theme/), [`account.saveMusic()`](/reference/telegram/functions/account/save-music/), [`account.saveRingtone()`](/reference/telegram/functions/account/save-ringtone/), [`account.updateTheme()`](/reference/telegram/functions/account/update-theme/), [`messages.faveSticker()`](/reference/telegram/functions/messages/fave-sticker/), [`messages.getStickerSet()`](/reference/telegram/functions/messages/get-sticker-set/), [`messages.reportMusicListen()`](/reference/telegram/functions/messages/report-music-listen/), [`messages.saveGif()`](/reference/telegram/functions/messages/save-gif/), [`messages.saveRecentSticker()`](/reference/telegram/functions/messages/save-recent-sticker/), [`stickers.addStickerToSet()`](/reference/telegram/functions/stickers/add-sticker-to-set/), [`stickers.changeStickerPosition()`](/reference/telegram/functions/stickers/change-sticker-position/), [`stickers.createStickerSet()`](/reference/telegram/functions/stickers/create-sticker-set/), [`stickers.removeStickerFromSet()`](/reference/telegram/functions/stickers/remove-sticker-from-set/), [`stickers.renameStickerSet()`](/reference/telegram/functions/stickers/rename-sticker-set/), [`stickers.replaceSticker()`](/reference/telegram/functions/stickers/replace-sticker/), [`stickers.setStickerSetThumb()`](/reference/telegram/functions/stickers/set-sticker-set-thumb/), [`stories.editStory()`](/reference/telegram/functions/stories/edit-story/), [`stories.sendStory()`](/reference/telegram/functions/stories/send-story/), [`users.getSavedMusicByID()`](/reference/telegram/functions/users/get-saved-music-by-id/)

[Schema sources](/reference/telegram/#provenance)
