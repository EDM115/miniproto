# stickers.addStickerToSet()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/stickers/add-sticker-to-set/

## Signature

```tl
stickers.addStickerToSet#8653febe stickerset:InputStickerSet sticker:InputStickerSetItem = messages.StickerSet;
```

## Result type

`messages.StickerSet`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| stickerset | InputStickerSet | — | — |  |
| sticker | InputStickerSetItem | — | — |  |

## Python binding

```python
from miniproto.raw.functions import StickersAddStickerToSet
```

Public access: `miniproto.raw.functions.StickersAddStickerToSet`.

## Result family

[`messages.StickerSet`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-sticker-set.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`STICKERPACK_STICKERS_TOO_MUCH`](https://edm115.github.io/miniproto/reference/telegram/errors/stickerpack-stickers-too-much.md) | There are too many stickers in this stickerpack, you can't add any more. |
| 400 | [`STICKERSET_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/stickerset-invalid.md) | The provided sticker set is invalid. |
| 400 | [`STICKERS_TOO_MUCH`](https://edm115.github.io/miniproto/reference/telegram/errors/stickers-too-much.md) | There are too many stickers in this stickerpack, you can't add any more. |
| 400 | [`STICKER_PNG_NOPNG`](https://edm115.github.io/miniproto/reference/telegram/errors/sticker-png-nopng.md) | One of the specified stickers is not a valid PNG file. |
| 400 | [`STICKER_TGS_NOTGS`](https://edm115.github.io/miniproto/reference/telegram/errors/sticker-tgs-notgs.md) | Invalid TGS sticker provided. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |
| 406 | [`STICKERSET_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/stickerset-invalid-406.md) | The provided sticker set is invalid. |

## Accepted types

[`InputStickerSet`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-sticker-set.md), [`InputStickerSetItem`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-sticker-set-item.md)
Known selected constructors: [`inputStickerSetAnimatedEmoji`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-sticker-set-animated-emoji.md), [`inputStickerSetAnimatedEmojiAnimations`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-sticker-set-animated-emoji-animations.md), [`inputStickerSetDice`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-sticker-set-dice.md), [`inputStickerSetEmojiChannelDefaultStatuses`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-sticker-set-emoji-channel-default-statuses.md), [`inputStickerSetEmojiDefaultStatuses`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-sticker-set-emoji-default-statuses.md), [`inputStickerSetEmojiDefaultTopicIcons`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-sticker-set-emoji-default-topic-icons.md), [`inputStickerSetEmojiGenericAnimations`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-sticker-set-emoji-generic-animations.md), [`inputStickerSetEmpty`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-sticker-set-empty.md), [`inputStickerSetID`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-sticker-set-id.md), [`inputStickerSetPremiumGifts`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-sticker-set-premium-gifts.md), [`inputStickerSetShortName`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-sticker-set-short-name.md), [`inputStickerSetTonGifts`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-sticker-set-ton-gifts.md), [`inputStickerSetItem`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-sticker-set-item.md)

## Returned types

[`messages.StickerSet`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-sticker-set.md)
Known selected constructors: [`messages.stickerSet`](https://edm115.github.io/miniproto/reference/telegram/types/messages/sticker-set.md), [`messages.stickerSetNotModified`](https://edm115.github.io/miniproto/reference/telegram/types/messages/sticker-set-not-modified.md)

## Related methods

[`channels.setEmojiStickers()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/set-emoji-stickers.md), [`channels.setStickers()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/set-stickers.md), [`messages.getStickerSet()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-sticker-set.md), [`messages.installStickerSet()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/install-sticker-set.md), [`messages.toggleStickerSets()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/toggle-sticker-sets.md), [`messages.uninstallStickerSet()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/uninstall-sticker-set.md), [`stickers.changeSticker()`](https://edm115.github.io/miniproto/reference/telegram/functions/stickers/change-sticker.md), [`stickers.changeStickerPosition()`](https://edm115.github.io/miniproto/reference/telegram/functions/stickers/change-sticker-position.md), [`stickers.createStickerSet()`](https://edm115.github.io/miniproto/reference/telegram/functions/stickers/create-sticker-set.md), [`stickers.deleteStickerSet()`](https://edm115.github.io/miniproto/reference/telegram/functions/stickers/delete-sticker-set.md), [`stickers.removeStickerFromSet()`](https://edm115.github.io/miniproto/reference/telegram/functions/stickers/remove-sticker-from-set.md), [`stickers.renameStickerSet()`](https://edm115.github.io/miniproto/reference/telegram/functions/stickers/rename-sticker-set.md), [`stickers.replaceSticker()`](https://edm115.github.io/miniproto/reference/telegram/functions/stickers/replace-sticker.md), [`stickers.setStickerSetThumb()`](https://edm115.github.io/miniproto/reference/telegram/functions/stickers/set-sticker-set-thumb.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
