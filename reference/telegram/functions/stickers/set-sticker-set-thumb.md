# stickers.setStickerSetThumb()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/stickers/set-sticker-set-thumb/

## Signature

```tl
stickers.setStickerSetThumb#a76a5392 flags:# stickerset:InputStickerSet thumb:flags.0?InputDocument thumb_document_id:flags.1?long = messages.StickerSet;
```

## Result type

`messages.StickerSet`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| stickerset | InputStickerSet | — | — |  |
| thumb | flags.0?InputDocument | flags.0 | — |  |
| thumb_document_id | flags.1?long | flags.1 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| thumb | 0 | Controlled by `flags`; present when this bit is set. |
| thumb_document_id | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.functions import StickersSetStickerSetThumb
```

Public access: `miniproto.raw.functions.StickersSetStickerSetThumb`.

## Result family

[`messages.StickerSet`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-sticker-set.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`STICKERSET_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/stickerset-invalid.md) | The provided sticker set is invalid. |
| 400 | [`STICKER_THUMB_PNG_NOPNG`](https://edm115.github.io/miniproto/reference/telegram/errors/sticker-thumb-png-nopng.md) | Incorrect stickerset thumb file provided, PNG / WEBP expected. |
| 400 | [`STICKER_THUMB_TGS_NOTGS`](https://edm115.github.io/miniproto/reference/telegram/errors/sticker-thumb-tgs-notgs.md) | Incorrect stickerset TGS thumb file provided. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

[`InputDocument`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-document.md), [`InputStickerSet`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-sticker-set.md)
Known selected constructors: [`inputDocument`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-document.md), [`inputDocumentEmpty`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-document-empty.md), [`inputStickerSetAnimatedEmoji`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-sticker-set-animated-emoji.md), [`inputStickerSetAnimatedEmojiAnimations`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-sticker-set-animated-emoji-animations.md), [`inputStickerSetDice`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-sticker-set-dice.md), [`inputStickerSetEmojiChannelDefaultStatuses`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-sticker-set-emoji-channel-default-statuses.md), [`inputStickerSetEmojiDefaultStatuses`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-sticker-set-emoji-default-statuses.md), [`inputStickerSetEmojiDefaultTopicIcons`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-sticker-set-emoji-default-topic-icons.md), [`inputStickerSetEmojiGenericAnimations`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-sticker-set-emoji-generic-animations.md), [`inputStickerSetEmpty`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-sticker-set-empty.md), [`inputStickerSetID`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-sticker-set-id.md), [`inputStickerSetPremiumGifts`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-sticker-set-premium-gifts.md), [`inputStickerSetShortName`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-sticker-set-short-name.md), [`inputStickerSetTonGifts`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-sticker-set-ton-gifts.md)

## Returned types

[`messages.StickerSet`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-sticker-set.md)
Known selected constructors: [`messages.stickerSet`](https://edm115.github.io/miniproto/reference/telegram/types/messages/sticker-set.md), [`messages.stickerSetNotModified`](https://edm115.github.io/miniproto/reference/telegram/types/messages/sticker-set-not-modified.md)

## Related methods

[`account.createTheme()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/create-theme.md), [`account.saveMusic()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/save-music.md), [`account.saveRingtone()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/save-ringtone.md), [`account.updateTheme()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/update-theme.md), [`channels.setEmojiStickers()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/set-emoji-stickers.md), [`channels.setStickers()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/set-stickers.md), [`messages.faveSticker()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/fave-sticker.md), [`messages.getStickerSet()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-sticker-set.md), [`messages.installStickerSet()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/install-sticker-set.md), [`messages.reportMusicListen()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/report-music-listen.md), [`messages.saveGif()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/save-gif.md), [`messages.saveRecentSticker()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/save-recent-sticker.md), [`messages.toggleStickerSets()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/toggle-sticker-sets.md), [`messages.uninstallStickerSet()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/uninstall-sticker-set.md), [`stickers.addStickerToSet()`](https://edm115.github.io/miniproto/reference/telegram/functions/stickers/add-sticker-to-set.md), [`stickers.changeSticker()`](https://edm115.github.io/miniproto/reference/telegram/functions/stickers/change-sticker.md), [`stickers.changeStickerPosition()`](https://edm115.github.io/miniproto/reference/telegram/functions/stickers/change-sticker-position.md), [`stickers.createStickerSet()`](https://edm115.github.io/miniproto/reference/telegram/functions/stickers/create-sticker-set.md), [`stickers.deleteStickerSet()`](https://edm115.github.io/miniproto/reference/telegram/functions/stickers/delete-sticker-set.md), [`stickers.removeStickerFromSet()`](https://edm115.github.io/miniproto/reference/telegram/functions/stickers/remove-sticker-from-set.md), [`stickers.renameStickerSet()`](https://edm115.github.io/miniproto/reference/telegram/functions/stickers/rename-sticker-set.md), [`stickers.replaceSticker()`](https://edm115.github.io/miniproto/reference/telegram/functions/stickers/replace-sticker.md), [`stories.editStory()`](https://edm115.github.io/miniproto/reference/telegram/functions/stories/edit-story.md), [`stories.sendStory()`](https://edm115.github.io/miniproto/reference/telegram/functions/stories/send-story.md), [`users.getSavedMusicByID()`](https://edm115.github.io/miniproto/reference/telegram/functions/users/get-saved-music-by-id.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
